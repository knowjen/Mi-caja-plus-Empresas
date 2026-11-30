from datetime import date

from empresas.servicios.saldos_servicio import SaldoInicialServicio
from empresas.servicios.clasificacion_mipyme_servicio import (
    ClasificacionMiPyMEServicio
)

from empresas.modelos.excepciones_dominio import ExcepcionDominio
from decimal import Decimal, InvalidOperation
from flask import Blueprint, jsonify, request
import re
from mysql.connector.errors import IntegrityError
from empresas.seguridad.autenticacion import consultar_agw_usuarios
from empresas.servicios.empresa_servicio import EmpresaServicio
from empresas.modelos.empresa_modelo import EmpresaModelo
from empresas.repositorios.empresa_repositorio import EmpresaRepositorio
import base64


empresa_bp = Blueprint("empresas", __name__)


SECTORES_MIPYME_VALIDOS = (
    "Manufactura",
    "Servicios",
    "Comercio"
)


servicio = EmpresaServicio()
repositorio = EmpresaRepositorio()
clasificacion_servicio = ClasificacionMiPyMEServicio()

def validar_texto(valor, campo, maximo, obligatorio=True):
    if valor is None:
        if obligatorio:
            raise ValueError(f"El campo {campo} es obligatorio.")
        return None

    if not isinstance(valor, str):
        raise ValueError(f"El campo {campo} debe ser texto.")

    valor = valor.strip()

    if obligatorio and not valor:
        raise ValueError(f"El campo {campo} no puede estar vacío.")

    if len(valor) > maximo:
        raise ValueError(
            f"El campo {campo} admite máximo {maximo} caracteres."
        )

    return valor


def validar_telefono(valor):
    telefono = str(valor).strip()

    if not re.fullmatch(r"[0-9]{10}", telefono):
        raise ValueError(
            "El teléfono debe contener exactamente 10 dígitos."
        )

    return telefono


def validar_email(valor):
    if valor is None or valor == "":
        return None

    if not isinstance(valor, str):
        raise ValueError("El correo electrónico debe ser texto.")

    valor = valor.strip()

    if len(valor) > 255:
        raise ValueError("El correo admite máximo 255 caracteres.")

    patron = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.fullmatch(patron, valor):
        raise ValueError("El correo electrónico no tiene un formato válido.")

    return valor

def validar_nit(valor):
    nit = str(valor).strip()

    if not re.fullmatch(r"[0-9]{1,11}", nit):
        raise ValueError(
            "El NIT debe contener únicamente números y máximo 11 dígitos."
        )

    return nit


def validar_digito_verificacion(valor):
    if isinstance(valor, bool):
        raise ValueError("El dígito de verificación debe ser un entero.")

    try:
        digito = int(valor)
    except (ValueError, TypeError):
        raise ValueError(
            "El dígito de verificación debe ser un número entero."
        )

    if str(valor).strip() not in [str(digito)] or not 0 <= digito <= 9:
        raise ValueError(
            "El dígito de verificación debe estar entre 0 y 9."
        )

    return digito




def obtener_token():
    """
    Extrae el token Bearer y recupera el token original
    desde su representación Base64 URL-safe.
    """

    autorizacion = request.headers.get("Authorization", "")

    if not autorizacion.startswith("Bearer "):
        return None

    token = autorizacion[7:].strip()

    if not token.startswith("b64u."):
        return None

    token_codificado = token[5:]

    try:
        # Recuperar el relleno de Base64.
        token_codificado += "=" * (-len(token_codificado) % 4)

        token_original = base64.urlsafe_b64decode(
            token_codificado
        ).decode("utf-8")

        return token_original if token_original else None

    except (ValueError, UnicodeDecodeError):
        return None


def verificar_autorizacion(nit=""):
    """
    Valida la sesión mediante el AGW de Usuarios.
    """

    token = obtener_token()
    if not token:
        return None, (jsonify({
            "ok": False,
            "error": "Falta el token de autenticación."
        }), 401)

    sesion = consultar_agw_usuarios(
        token=token,
        modulo="empresas",
        nit=nit
    )

    if not sesion.get("ok"):
        codigo = sesion.get("codigo", 401)

        return None, (jsonify(sesion), codigo)

    return sesion, None



@empresa_bp.route("/api/empresas", methods=["POST"])
def crear_empresa():
    """
    Crea una empresa y vincula al usuario creador como CONTADOR.
    Requiere autorización global del rol CONTADOR.
    """

    # 1. Verificar la sesión sin NIT
    sesion, error = verificar_autorizacion()

    if error:
        return error

    # 2. Obtener los datos enviados
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "ok": False,
            "codigo": "JSON_INVALIDO",
            "error": "Se requiere un cuerpo JSON válido."
        }), 400

    # 3. Validar campos obligatorios
    campos_obligatorios = [
        "nit",
        "digito_verificacion",
        "nombre_comercial",
        "razon_social",
        "pais",
        "departamento",
        "direccion",
        "telefono",
        "representante_legal",
        "numero_identificacion_representante"
    ]

    faltantes = [
        campo for campo in campos_obligatorios
        if campo not in datos or datos[campo] is None
    ]

    if faltantes:
        return jsonify({
            "ok": False,
            "codigo": "CAMPOS_FALTANTES",
            "error": "Faltan campos obligatorios.",
            "campos": faltantes
        }), 400

    try:

        # 4. Normalizar los campos de texto
        campos_texto = [
            "nit",
            "nombre_comercial",
            "razon_social",
            "pais",
            "departamento",
            "direccion",
            "representante_legal",
            "numero_identificacion_representante"
        ]

        for campo in campos_texto:
            if not isinstance(datos[campo], str):
                return jsonify({
                    "ok": False,
                    "codigo": "TIPO_INVALIDO",
                    "error": f"El campo {campo} debe ser texto.",
                    "campo": campo
                }), 400

            datos[campo] = datos[campo].strip()

            if not datos[campo]:
                return jsonify({
                    "ok": False,
                    "codigo": "CAMPO_VACIO",
                    "error": f"El campo {campo} no puede estar vacío.",
                    "campo": campo
                }), 400

        # 5. Validar longitudes según la estructura de la BD
        limites = {
            "nit": 11,
            "nombre_comercial": 346,
            "razon_social": 346,
            "pais": 64,
            "departamento": 64,
            "direccion": 100,
            "representante_legal": 346,
            "numero_identificacion_representante": 10
        }

        for campo, limite in limites.items():
            if len(datos[campo]) > limite:
                return jsonify({
                    "ok": False,
                    "codigo": "LONGITUD_INVALIDA",
                    "error": (
                        f"El campo {campo} supera "
                        f"el máximo de {limite} caracteres."
                    ),
                    "campo": campo
                }), 400

        # 6. Validar NIT
        nit = datos["nit"]

        if not nit.isdigit():
            return jsonify({
                "ok": False,
                "codigo": "NIT_INVALIDO",
                "error": "El NIT debe contener únicamente números."
            }), 400

        # 7. Validar dígito de verificación
        digito = datos["digito_verificacion"]

        if isinstance(digito, bool):
            return jsonify({
                "ok": False,
                "codigo": "DIGITO_INVALIDO",
                "error": "El dígito de verificación debe ser un número entre 0 y 9."
            }), 400

        try:
            digito = int(digito)
        except (ValueError, TypeError):
            return jsonify({
                "ok": False,
                "codigo": "DIGITO_INVALIDO",
                "error": "El dígito de verificación debe ser un número entre 0 y 9."
            }), 400

        if not 0 <= digito <= 9:
            return jsonify({
                "ok": False,
                "codigo": "DIGITO_INVALIDO",
                "error": "El dígito de verificación debe estar entre 0 y 9."
            }), 400

        # 8. Validar teléfono
        telefono = str(datos["telefono"]).strip()

        if not re.fullmatch(r"\d{10}", telefono):
            return jsonify({
                "ok": False,
                "codigo": "TELEFONO_INVALIDO",
                "error": "El teléfono debe contener exactamente 10 dígitos."
            }), 400

        # 9. Validar correo electrónico, si fue proporcionado
        email = datos.get("email")

        if email is not None:
            if not isinstance(email, str):
                return jsonify({
                    "ok": False,
                    "codigo": "EMAIL_INVALIDO",
                    "error": "El correo electrónico debe ser texto."
                }), 400

            email = email.strip()

            if email and (
                len(email) > 255
                or not re.fullmatch(
                    r"[^@\s]+@[^@\s]+\.[^@\s]+",
                    email
                )
            ):
                return jsonify({
                    "ok": False,
                    "codigo": "EMAIL_INVALIDO",
                    "error": "El correo electrónico no tiene un formato válido."
                }), 400

            email = email or None

        # 10. Validar campos opcionales de texto
        campos_opcionales = [
            "codigo_actividad_economica",
            "ciudad"
        ]

        for campo in campos_opcionales:
            valor = datos.get(campo)

            if valor is not None:
                if not isinstance(valor, str):
                    return jsonify({
                        "ok": False,
                        "codigo": "TIPO_INVALIDO",
                        "error": f"El campo {campo} debe ser texto.",
                        "campo": campo
                    }), 400

                datos[campo] = valor.strip() or None

        if datos.get("codigo_actividad_economica"):
            if len(datos["codigo_actividad_economica"]) > 50:
                return jsonify({
                    "ok": False,
                    "codigo": "LONGITUD_INVALIDA",
                    "error": "El código de actividad económica supera los 50 caracteres."
                }), 400

        if datos.get("ciudad") and len(datos["ciudad"]) > 32:
            return jsonify({
                "ok": False,
                "codigo": "LONGITUD_INVALIDA",
                "error": "La ciudad supera los 32 caracteres."
            }), 400

        # 11. Validar régimen tributario
        regimen = datos.get("regimen_fiscal_tributario")

        regimenes_validos = [
            "ORDINARIO",
            "SIMPLE_RST",
            "RTE_ESAL"
        ]

        if regimen is not None and regimen not in regimenes_validos:
            return jsonify({
                "ok": False,
                "codigo": "REGIMEN_INVALIDO",
                "error": "El régimen fiscal tributario no es válido."
            }), 400

        # 12. Validar modo de inicialización
        modo = datos.get("modo_inicializacion")

        modos_validos = [
            "EN_BLANCO",
            "CON_SALDOS"
        ]

        if modo not in modos_validos:
            return jsonify({
                "ok": False,
                "codigo": "MODO_INVALIDO",
                "error": "Debes seleccionar un modo de inicialización válido."
            }), 400

        # 13. Validar apertura bloqueada
        apertura = datos.get("apertura_bloqueada", False)

        if apertura not in (True, False, 0, 1):
            return jsonify({
                "ok": False,
                "codigo": "APERTURA_INVALIDA",
                "error": "El campo apertura_bloqueada debe ser verdadero o falso."
            }), 400

        apertura = bool(apertura)

        # 14. Convertir fecha fiscal
        fecha_fiscal = datos.get("fecha_inicio_fiscal")

        if fecha_fiscal is not None:
            if not isinstance(fecha_fiscal, str):
                return jsonify({
                    "ok": False,
                    "codigo": "FECHA_INVALIDA",
                    "error": "La fecha fiscal debe tener formato YYYY-MM-DD."
                }), 400

            try:
                fecha_fiscal = date.fromisoformat(fecha_fiscal)
            except ValueError:
                return jsonify({
                    "ok": False,
                    "codigo": "FECHA_INVALIDA",
                    "error": "La fecha fiscal no es válida. Usa YYYY-MM-DD."
                }), 400
                

        # 15. Validar y calcular clasificación MiPyME

        actividad_mipyme = datos.get("sector_economico_mipyme")
        ingreso_minimo = datos.get("ingreso_minimo")
        ingreso_maximo = datos.get("ingreso_maximo")

        if not isinstance(actividad_mipyme, str):
            return jsonify({
                "ok": False,
                "codigo": "SECTOR_MIPYME_INVALIDO",
                "error": "Debes seleccionar un sector económico válido."
            }), 400

        actividad_mipyme = actividad_mipyme.strip().title()

        if actividad_mipyme not in SECTORES_MIPYME_VALIDOS:
            return jsonify({
                "ok": False,
                "codigo": "SECTOR_MIPYME_INVALIDO",
                "error": "El sector económico seleccionado no es válido."
            }), 400

        if ingreso_minimo is None or ingreso_maximo is None:
            return jsonify({
                "ok": False,
                "codigo": "INGRESOS_FALTANTES",
                "error": "Debes proporcionar ambos ingresos."
            }), 400

        clasificacion = clasificacion_servicio.clasificar_intervalo(
            actividad=actividad_mipyme,
            ingreso_minimo=ingreso_minimo,
            ingreso_maximo=ingreso_maximo
        )

        id_clasificacion = clasificacion["id_clasificacion"]
        
        # Datos del saldo inicial.
        datos_saldo = None

        if modo == "CON_SALDOS":

            # La fecha fiscal es obligatoria cuando hay saldos iniciales.
            if fecha_fiscal is None:
                raise ValueError(
                    "La fecha de inicio fiscal es obligatoria "
                    "cuando la empresa se inicializa con saldos."
                )

            # Validar los totales enviados por el frontend.
            resultado_validacion = SaldoInicialServicio.validar_totales(
                total_debitos=datos.get("total_debitos"),
                total_creditos=datos.get("total_creditos")
            )

            if not resultado_validacion["ok"]:
                raise ValueError(resultado_validacion["error"])

            datos_saldo = resultado_validacion["datos"]

        elif modo == "EN_BLANCO":

            datos_saldo = None

        else:
            raise ValueError(
                "El modo de inicialización no es válido."
            )

            

        empresa = EmpresaModelo(
            nit=nit,
            digito_verificacion=digito,
            nombre_comercial=datos["nombre_comercial"],
            razon_social=datos["razon_social"],
            codigo_actividad_economica=datos.get(
                "codigo_actividad_economica"
            ),
            pais=datos["pais"],
            departamento=datos["departamento"],
            ciudad=datos.get("ciudad"),
            direccion=datos["direccion"],
            telefono=telefono,
            email=email,
            regimen_fiscal_tributario=regimen,
            fecha_inicio_fiscal=fecha_fiscal,
            modo_inicializacion=modo,
            apertura_bloqueada=apertura,
            id_clasificacion=id_clasificacion,
            estado="ACTIVO",
            marca_tiempo=None,
            autorizado_por=sesion.get("autorizado_por"),
            representante_legal=datos["representante_legal"],
            numero_identificacion_representante=(
                datos["numero_identificacion_representante"]
            )
        )

        # 16. Ejecutar el servicio de creación
        resultado = servicio.crear_empresa(
            empresa,
            sesion,
            datos_saldo=datos_saldo
        )

        respuesta = {
            "ok": True,
            "mensaje": "Empresa creada correctamente.",
            "nit": empresa.nit,
            "id_usuario_empresa": resultado["id_usuario_empresa"]
        }

        if resultado.get("saldo_inicial"):
            respuesta["saldo_inicial"] = resultado["saldo_inicial"]

        return jsonify(respuesta), 201
        
    except ExcepcionDominio as error:
        return jsonify({
            "ok": False,
            "codigo": "CLASIFICACION_INVALIDA",
            "error": error.mensaje
        }), 400

    except PermissionError as error:
        return jsonify({
            "ok": False,
            "codigo": "SIN_PERMISOS",
            "error": str(error)
        }), 403

    except (ValueError, TypeError) as error:
        return jsonify({
            "ok": False,
            "codigo": "DATOS_INVALIDOS",
            "error": f"Datos inválidos: {error}"
        }), 400

    except IntegrityError as error:

        if error.errno == 1062:
            return jsonify({
                "ok": False,
                "codigo": "NIT_DUPLICADO",
                "error": "El NIT ingresado ya se encuentra registrado."
            }), 409

        print(f"ERROR DE INTEGRIDAD: {error}")

        return jsonify({
            "ok": False,
            "codigo": "ERROR_INTEGRIDAD",
            "error": "Los datos enviados no cumplen las restricciones de la base de datos."
        }), 400

    except Exception as error:
        print(f"ERROR AL CREAR EMPRESA: {error}")

        return jsonify({
            "ok": False,
            "codigo": "ERROR_INTERNO",
            "error": "No fue posible crear la empresa."
        }), 500




@empresa_bp.route("/api/empresas", methods=["GET"])
def listar_empresas():
    """
    Lista las empresas asociadas al usuario autenticado.
    """

    sesion, error = verificar_autorizacion()

    if error:
        return error

    try:
        empresas = servicio.listar_empresas(sesion)

        return jsonify({
            "ok": True,
            "total": len(empresas),
            "empresas": empresas
        }), 200

    except PermissionError as error:
        return jsonify({
            "ok": False,
         "error": str(error)
        }), 403

    except Exception:
        return jsonify({
            "ok": False,
            "error": "No fue posible consultar las empresas."
        }), 500


@empresa_bp.route("/api/empresas/<string:nit>", methods=["GET"])
def obtener_empresa(nit):
    """
    Consulta una empresa si el usuario tiene
    una asociación activa con ella.
    """

    sesion, error = verificar_autorizacion(nit)

    if error:
        return error

    try:
        empresa = servicio.obtener_empresa(nit, sesion)

        return jsonify({
            "ok": True,
            "empresa": empresa
        }), 200

    except LookupError as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 404
        
    except PermissionError as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 403

    except Exception:
        return jsonify({
            "ok": False,
            "error": "No fue posible consultar la empresa."
        }), 500


@empresa_bp.route("/api/empresas/<string:nit>", methods=["PUT"])
def actualizar_empresa(nit):
    """
    Actualiza los datos de una empresa.
    Requiere autorización del AGW y rol permitido.
    """

    sesion, error = verificar_autorizacion(nit)

    if error:
        return error

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "ok": False,
            "error": "Se requiere un cuerpo JSON válido."
        }), 400

    # El NIT se toma de la URL, no del cuerpo enviado.
    datos["nit"] = nit

    campos_obligatorios = [
        "digito_verificacion",
        "nombre_comercial",
        "razon_social",
        "pais",
        "departamento",
        "direccion",
        "telefono",
        "representante_legal",
        "numero_identificacion_representante"
    ]

    faltantes = [
        campo for campo in campos_obligatorios
        if campo not in datos or datos[campo] is None
    ]

    if faltantes:
        return jsonify({
            "ok": False,
            "error": "Faltan campos obligatorios.",
            "campos": faltantes
        }), 400

    try:
        fecha_fiscal = datos.get("fecha_inicio_fiscal")

        if fecha_fiscal:
            fecha_fiscal = date.fromisoformat(fecha_fiscal)

        empresa = EmpresaModelo(
            nit=nit,
            digito_verificacion=int(datos["digito_verificacion"]),
            nombre_comercial=datos["nombre_comercial"],
            razon_social=datos["razon_social"],
            codigo_actividad_economica=datos.get(
                "codigo_actividad_economica"
            ),
            pais=datos["pais"],
            departamento=datos["departamento"],
            ciudad=datos.get("ciudad"),
            direccion=datos["direccion"],
            telefono=datos["telefono"],
            email=datos.get("email"),
            regimen_fiscal_tributario=datos.get(
                "regimen_fiscal_tributario"
            ),
            fecha_inicio_fiscal=fecha_fiscal,
            modo_inicializacion=datos.get("modo_inicializacion"),
            apertura_bloqueada=datos.get("apertura_bloqueada", False),
            id_clasificacion=datos.get("id_clasificacion"),
            estado="ACTIVO",
            marca_tiempo=None,
            autorizado_por=sesion.get("autorizado_por"),
            representante_legal=datos["representante_legal"],
            numero_identificacion_representante=datos[
                "numero_identificacion_representante"
            ]
        )

        resultado = servicio.actualizar_empresa(empresa, sesion)

        if not resultado:
            return jsonify({
                "ok": False,
                "error": "No se realizaron cambios en la empresa."
            }), 409

        return jsonify({
            "ok": True,
            "mensaje": "Empresa actualizada correctamente."
        }), 200

    except PermissionError as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 403

    except (ValueError, TypeError) as error:
        return jsonify({
            "ok": False,
            "error": f"Datos inválidos: {error}"
        }), 400

    except LookupError as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 404

    except Exception:
        return jsonify({
            "ok": False,
            "error": "No fue posible actualizar la empresa."
        }), 500
        

@empresa_bp.route(
    "/api/empresas/<string:nit>/estado",
    methods=["PATCH"]
)
def cambiar_estado_empresa(nit):
    """
    Activa o inactiva una empresa.
    """

    sesion, error = verificar_autorizacion(nit)

    if error:
        return error

    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "ok": False,
            "error": "Se requiere un cuerpo JSON válido."
        }), 400

    estado = datos.get("estado")

    if estado not in ("ACTIVO", "INACTIVO"):
        return jsonify({
            "ok": False,
            "error": "El estado debe ser ACTIVO o INACTIVO."
        }), 400

    try:
        resultado = servicio.cambiar_estado_empresa(
            nit,
            estado,
            sesion
        )

        if not resultado:
            return jsonify({
                "ok": False,
                "error": "No se encontró la empresa para actualizar."
            }), 404

        return jsonify({
            "ok": True,
            "mensaje": "Estado actualizado correctamente.",
            "estado": estado
        }), 200

    except PermissionError as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 403

    except LookupError as error:
        return jsonify({
            "ok": False,
            "error": str(error)
        }), 404

    except Exception:
        return jsonify({
            "ok": False,
            "error": "No fue posible cambiar el estado."
        }), 500

