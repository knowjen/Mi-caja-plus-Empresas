from seguridad import (
    generar_hash_contrasena,
    verificar_contrasena,
    generar_token_identidad,
    verificar_token_identidad,
    verificar_acceso_modulo
)
from repositorios import (
    obtener_por_id,
    obtener_por_correo,
    obtener_por_identificacion,
    actualizar_contrasena,
    listar_empresas_de_usuario,
    verificar_vinculo_activo
)


def autenticar_usuario_login(credencial: str, contrasena: str) -> dict:
    if not (isinstance(credencial, str) and isinstance(contrasena, str)):
        return {
            "ok": False,
            "codigo": 400,
            "error": "Formato de credenciales invalido."
        }

    credencial_limpia = credencial.strip()
    if not credencial_limpia or not contrasena:
        return {
            "ok": False,
            "codigo": 400,
            "error": "Debe ingresar su usuario/correo y contrasena."
        }

    if "@" in credencial_limpia:
        usuario_bd = obtener_por_correo(credencial_limpia)
    else:
        usuario_bd = obtener_por_identificacion(credencial_limpia)

    if not usuario_bd:
        verificar_contrasena(contrasena, "")
        return {
            "ok": False,
            "codigo": 401,
            "error": "Credenciales incorrectas.",
            "redirigir_a": "/index.html"
        }

    if not verificar_contrasena(contrasena, usuario_bd["contrasena"]):
        return {
            "ok": False,
            "codigo": 401,
            "error": "Credenciales incorrectas.",
            "redirigir_a": "/index.html"
        }

    if usuario_bd["estado"] != "ACTIVO":
        return {
            "ok": False,
            "codigo": 403,
            "error": "Su cuenta de usuario se encuentra INACTIVA. Contacte al Contador.",
            "redirigir_a": "/index.html"
        }

    token = generar_token_identidad(
        id_usuario=usuario_bd["id_usuario"],
        rol=usuario_bd["rol"],
        uso="SESION"
    )
    empresas_asignadas = listar_empresas_de_usuario(
        id_usuario=usuario_bd["id_usuario"],
        solo_activas=True
    )

    return {
        "ok": True,
        "codigo": 200,
        "token": token,
        "usuario": {
            "id_usuario": usuario_bd["id_usuario"],
            "nombre": usuario_bd["nombre"],
            "rol": usuario_bd["rol"],
            "correo_electronico": usuario_bd["correo_electronico"]
        },
        "empresas": empresas_asignadas,
        "redirigir_a": "/empresas"
    }


def solicitar_recuperacion_clave(correo_electronico: str, identificacion: str) -> dict:
    if not (isinstance(correo_electronico, str) and isinstance(identificacion, str)):
        return {"ok": False, "codigo": 400, "error": "Datos invalidos."}

    correo_limpio = correo_electronico.strip().lower()
    ident_limpia = identificacion.strip()

    usuario_bd = obtener_por_correo(correo_limpio)

    if (
        not usuario_bd
        or usuario_bd["identificacion"] != ident_limpia
        or usuario_bd["estado"] != "ACTIVO"
    ):
        return {
            "ok": False,
            "codigo": 401,
            "error": "Los datos ingresados no coinciden con una cuenta activa."
        }

    token_recuperacion = generar_token_identidad(
        id_usuario=usuario_bd["id_usuario"],
        rol=usuario_bd["rol"],
        uso="RECUPERACION"
    )

    return {
        "ok": True,
        "codigo": 200,
        "token_recuperacion": token_recuperacion,
        "redirigir_a": "/nuevacontra.html"
    }


def confirmar_nueva_clave(token_recuperacion: str, nueva_contrasena: str) -> dict:
    if not (isinstance(token_recuperacion, str) and isinstance(nueva_contrasena, str)):
        return {"ok": False, "codigo": 400, "error": "Parametros invalidos."}

    datos_token = verificar_token_identidad(
        token_recuperacion,
        uso_esperado="RECUPERACION"
    )
    if not datos_token:
        return {
            "ok": False,
            "codigo": 401,
            "error": "El enlace de recuperacion es invalido o ha expirado.",
            "redirigir_a": "/recuperar.html"
        }

    id_usuario = datos_token["sub"]
    usuario_bd = obtener_por_id(id_usuario)
    if not usuario_bd or usuario_bd["estado"] != "ACTIVO":
        return {
            "ok": False,
            "codigo": 403,
            "error": "Cuenta no disponible para cambio de contrasena.",
            "redirigir_a": "/index.html"
        }

    try:
        nuevo_hash = generar_hash_contrasena(nueva_contrasena)
    except ValueError as err:
        return {"ok": False, "codigo": 400, "error": str(err)}

    autor = f"{id_usuario} (RECUPERACION)"
    actualizado = actualizar_contrasena(id_usuario, nuevo_hash, autor)

    if not actualizado:
        return {"ok": False, "codigo": 500, "error": "No se pudo actualizar la contrasena."}

    return {
        "ok": True,
        "codigo": 200,
        "mensaje": "Contrasena actualizada exitosamente.",
        "redirigir_a": "/index.html"
    }


def autorizar_peticion_agw(token: str, modulo_destino: str, nit_empresa: str = "") -> dict:
    verificacion = verificar_acceso_modulo(token, modulo_destino)
    if not verificacion["ok"]:
        return verificacion

    id_usuario = verificacion["id_usuario"]

    usuario_bd = obtener_por_id(id_usuario)
    if not usuario_bd or usuario_bd["estado"] != "ACTIVO":
        return {
            "ok": False,
            "codigo": 401,
            "error": "El usuario ya no se encuentra ACTIVO en el sistema.",
            "redirigir_a": "/index.html"
        }

    nit_limpio = nit_empresa.strip() if isinstance(nit_empresa, str) else ""
    if nit_limpio:
        vinculo = verificar_vinculo_activo(id_usuario, nit_limpio)
        if not vinculo:
            return {
                "ok": False,
                "codigo": 403,
                "error": f"No tiene asignacion ACTIVA para operar en la empresa con NIT {nit_limpio}.",
                "redirigir_a": "/empresas"
            }
        verificacion["nit_autorizado"] = nit_limpio
        verificacion["rol_en_empresa"] = vinculo["rol"]

    verificacion["nombre"] = usuario_bd["nombre"]
    return verificacion