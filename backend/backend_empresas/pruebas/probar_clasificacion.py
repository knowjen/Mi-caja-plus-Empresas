
from empresas.servicios.clasificacion_mipyme_servicio import (
    ClasificacionMiPyMEServicio
)
from empresas.modelos.excepciones_dominio import ExcepcionDominio


servicio = ClasificacionMiPyMEServicio()

pruebas = [
    {
        "nombre": "Manufactura - Micro",
        "actividad": "MANUFACTURA",
        "minimo": 100000000,
        "maximo": 500000000,
        "esperado": "1"
    },
    {
        "nombre": "Manufactura - Pequeña",
        "actividad": "MANUFACTURA",
        "minimo": 1000000000,
        "maximo": 2000000000,
        "esperado": "2"
    },
    {
        "nombre": "Manufactura - Mediana",
        "actividad": "MANUFACTURA",
        "minimo": 8000000000,
        "maximo": 10000000000,
        "esperado": "3"
    },
    {
        "nombre": "Servicios - Micro",
        "actividad": "SERVICIOS",
        "minimo": 100000000,
        "maximo": 500000000,
        "esperado": "4"
    },
    {
        "nombre": "Comercio - Pequeña",
        "actividad": "COMERCIO",
        "minimo": 2000000000,
        "maximo": 5000000000,
        "esperado": "8"
    },
    {
        "nombre": "Manufactura - Gran Empresa",
        "actividad": "MANUFACTURA",
        "minimo": 60000000000,
        "maximo": 65000000000,
        "esperado": None
    },
    {
        "nombre": "Límite compartido - Manufactura",
        "actividad": "MANUFACTURA",
        "minimo": 808000000,
        "maximo": 808000000,
        "esperado": "2"
    }
]

print("\n===== PRUEBAS DE CLASIFICACIÓN =====\n")

for prueba in pruebas:
    try:
        resultado = servicio.clasificar_intervalo(
            actividad=prueba["actividad"],
            ingreso_minimo=prueba["minimo"],
            ingreso_maximo=prueba["maximo"]
        )

        correcto = (
            str(resultado["id_clasificacion"])
            if resultado["id_clasificacion"] is not None
            else None
        ) == prueba["esperado"]

        print(
            f"{'CORRECTO' if correcto else 'ERROR'} | "
            f"{prueba['nombre']} | "
            f"ID obtenido: {resultado['id_clasificacion']} | "
            f"Tipo: {resultado['tipo_mipyme']}"
        )

    except ExcepcionDominio as error:
        print(f"ERROR | {prueba['nombre']} | {error.mensaje}")


print("\n===== PRUEBAS DE VALIDACIÓN =====\n")

validaciones = [
    {
        "nombre": "Intervalo que supera el límite de mediana",
        "actividad": "MANUFACTURA",
        "minimo": 59000000000,
        "maximo": 60000000000
    },
    {
        "nombre": "Ingreso mínimo superior al máximo",
        "actividad": "MANUFACTURA",
        "minimo": 2000000000,
        "maximo": 1000000000
    },
    {
        "nombre": "Actividad inválida",
        "actividad": "AGRICULTURA",
        "minimo": 100000000,
        "maximo": 200000000
    }
]

for prueba in validaciones:
    try:
        servicio.clasificar_intervalo(
            actividad=prueba["actividad"],
            ingreso_minimo=prueba["minimo"],
            ingreso_maximo=prueba["maximo"]
        )

        print(f"ERROR | {prueba['nombre']} | Se esperaba rechazo")

    except ExcepcionDominio as error:
        print(f"CORRECTO | {prueba['nombre']} | {error.mensaje}")
