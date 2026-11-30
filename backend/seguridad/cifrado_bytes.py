import hashlib
import hmac
import os
import base64
from dotenv import load_dotenv

load_dotenv()

PEPPER_SERVIDOR = os.getenv("PEPPER_SERVIDOR").encode("utf-8")[:64]
COSTO_CPU_MEMORIA = int(os.getenv("COSTO_CPU_MEMORIA"))
TAMANO_BLOQUE = int(os.getenv("TAMANO_BLOQUE"))
PARALELISMO = int(os.getenv("PARALELISMO"))
LONGITUD_SAL = int(os.getenv("LONGITUD_SAL"))
LONGITUD_DERIVADA = int(os.getenv("LONGITUD_DERIVADA"))
MAX_LARGO_CONTRASENA = int(os.getenv("MAX_LARGO_CONTRASENA"))

_SAL_SENUELO = b"\x00" * LONGITUD_SAL


def _derivar_bloque_bytes(contrasena_plana: str, sal: bytes) -> bytes:
    pre_sello = hashlib.blake2b(
        contrasena_plana.encode("utf-8"),
        key=PEPPER_SERVIDOR,
        digest_size=64,
        person=b"MCP2_AUTH_V1"
    ).digest()

    return hashlib.scrypt(
        password=pre_sello,
        salt=sal,
        n=COSTO_CPU_MEMORIA,
        r=TAMANO_BLOQUE,
        p=PARALELISMO,
        maxmem=32 * 1024 * 1024,
        dklen=LONGITUD_DERIVADA
    )

def generar_hash_contrasena(contrasena_plana: str) -> str:
    if not isinstance(contrasena_plana, str) or not (1 <= len(contrasena_plana) <= MAX_LARGO_CONTRASENA):
        raise ValueError("La contrasena debe tener entre 1 y 128 caracteres.")

    sal = os.urandom(LONGITUD_SAL)
    bloque_derivado = _derivar_bloque_bytes(contrasena_plana, sal)

    paquete_binario = sal + bloque_derivado

    return base64.b85encode(paquete_binario).decode("ascii")


def verificar_contrasena(contrasena_ingresada: str, hash_almacenado: str) -> bool:
    if not isinstance(contrasena_ingresada, str) or len(contrasena_ingresada) > MAX_LARGO_CONTRASENA:
        return False

    try:
        paquete_binario = base64.b85decode(hash_almacenado.encode("ascii"))

        if len(paquete_binario) != (LONGITUD_SAL + LONGITUD_DERIVADA):
            _derivar_bloque_bytes(contrasena_ingresada, _SAL_SENUELO)
            return False

        sal_extraida = paquete_binario[:LONGITUD_SAL]
        hash_original = paquete_binario[LONGITUD_SAL:]

        hash_calculado = _derivar_bloque_bytes(contrasena_ingresada, sal_extraida)

        return hmac.compare_digest(hash_original, hash_calculado)

    except (ValueError, TypeError):
        _derivar_bloque_bytes(contrasena_ingresada, _SAL_SENUELO)
        return False