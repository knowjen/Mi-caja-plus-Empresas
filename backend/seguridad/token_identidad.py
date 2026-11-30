import base64
import hashlib
import hmac
import json
import os
import time
from dotenv import load_dotenv

load_dotenv()

_clave_cruda = os.getenv("TOKEN_SECRET_KEY", "")
if len(_clave_cruda.encode("utf-8")) < 32:
    raise RuntimeError(
        "Error critico: TOKEN_SECRET_KEY debe tener al menos 32 bytes en el .env"
    )

CLAVE_FIRMA_TOKEN = _clave_cruda.encode("utf-8")[:64]
TIEMPO_EXPIRACION = int(os.getenv("TOKEN_EXPIRACION_SEGUNDOS", 28800))

SEPARADOR_TOKEN = ":"
MIN_LARGO_TOKEN = 40
MAX_LARGO_TOKEN = 512

ROLES_PERMITIDOS = frozenset({
    "CONTADOR", "AUXILIAR", "TESORERO", "FACTURADOR", "ALMACEN", "VENDEDORES"
})


def _firmar_cuerpo_b85(cuerpo_b85: str) -> bytes:
    return hashlib.blake2b(
        cuerpo_b85.encode("ascii"),
        key=CLAVE_FIRMA_TOKEN,
        digest_size=32,
        person=b"MCP2_TOKEN_V1"
    ).digest()


def generar_token_identidad(id_usuario: str, rol: str, uso: str = "SESION") -> str:
    id_limpio = id_usuario.strip() if isinstance(id_usuario, str) else ""
    if not (1 <= len(id_limpio) <= 9):
        raise ValueError("id_usuario debe tener entre 1 y 9 caracteres (varchar(9)).")

    rol_limpio = rol.strip().upper() if isinstance(rol, str) else ""
    if rol_limpio not in ROLES_PERMITIDOS:
        raise ValueError(f"Rol no valido en la BD: {rol}")

    if uso not in ("SESION", "RECUPERACION"):
        raise ValueError("Tipo de uso de token no valido.")

    ahora = int(time.time())
    duracion = 900 if uso == "RECUPERACION" else TIEMPO_EXPIRACION

    carga_util = {
        "sub": id_limpio,
        "rol": rol_limpio,
        "uso": uso,
        "iat": ahora,
        "exp": ahora + duracion,
        "jti": os.urandom(12).hex()
    }

    cuerpo_bytes = json.dumps(carga_util, separators=(",", ":")).encode("utf-8")
    cuerpo_b85 = base64.b85encode(cuerpo_bytes).decode("ascii")

    firma_bytes = _firmar_cuerpo_b85(cuerpo_b85)
    firma_b85 = base64.b85encode(firma_bytes).decode("ascii")

    return f"{cuerpo_b85}{SEPARADOR_TOKEN}{firma_b85}"


def verificar_token_identidad(token: str, uso_esperado: str = "SESION") -> dict | None:
    if not isinstance(token, str) or not (MIN_LARGO_TOKEN <= len(token) <= MAX_LARGO_TOKEN):
        return None

    if SEPARADOR_TOKEN not in token:
        return None

    try:
        cuerpo_b85, firma_b85 = token.rsplit(SEPARADOR_TOKEN, 1)

        firma_recibida = base64.b85decode(firma_b85.encode("ascii"))
        if len(firma_recibida) != 32:
            return None

        firma_calculada = _firmar_cuerpo_b85(cuerpo_b85)
        if not hmac.compare_digest(firma_recibida, firma_calculada):
            return None

        cuerpo_bytes = base64.b85decode(cuerpo_b85.encode("ascii"))
        datos = json.loads(cuerpo_bytes.decode("utf-8"))

        if not isinstance(datos, dict):
            return None

        ahora = int(time.time())
        exp = datos.get("exp")
        iat = datos.get("iat")
        sub = datos.get("sub")
        rol = datos.get("rol")
        uso = datos.get("uso")

        if not isinstance(exp, int) or not isinstance(iat, int):
            return None

        if ahora >= exp or iat > (ahora + 60):
            return None

        if not isinstance(sub, str) or not (1 <= len(sub) <= 9):
            return None

        if rol not in ROLES_PERMITIDOS or uso != uso_esperado:
            return None

        return datos

    except (ValueError, TypeError, KeyError, UnicodeDecodeError, json.JSONDecodeError):
        return None