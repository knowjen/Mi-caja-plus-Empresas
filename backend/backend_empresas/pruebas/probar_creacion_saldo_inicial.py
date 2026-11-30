
from decimal import Decimal

from empresas.servicios.saldos_servicio import (
    SaldoInicialServicio
)


resultado = SaldoInicialServicio.crear_saldo_inicial(
    nit="900123457",
    fecha_apertura="2026-01-01",
    total_debitos=Decimal("5000000.00"),
    total_creditos=Decimal("5000000.00")
)

print("\n===== RESULTADO DE LA PRUEBA =====")

if resultado["ok"]:
    print("CREACIÓN EXITOSA")
    print("Mensaje:", resultado["mensaje"])

    datos = resultado["datos"]

    print("\nCabecera:")
    print("ID:", datos["id_saldo_inicial"])
    print("NIT:", datos["nit"])
    print("Fecha:", datos["fecha_apertura"])
    print("Débitos:", datos["total_debitos"])
    print("Créditos:", datos["total_creditos"])
    print("Estado:", datos["estado"])

    print("\nDetalles:")

    for detalle in datos["detalles"]:
        print(detalle)

else:
    print("ERROR EN LA CREACIÓN")
    print(resultado["error"])
 