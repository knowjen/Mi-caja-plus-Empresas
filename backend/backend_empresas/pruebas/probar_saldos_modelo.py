
from decimal import Decimal

from empresas.modelos.saldos_modelo import (
    SaldoInicialModelo,
    DetalleSaldoInicialModelo
)

saldo = SaldoInicialModelo(
    id_saldo_inicial="SAL000010",
    nit="901900025",
    fecha_apertura="2026-11-29",
    detalles=[
        DetalleSaldoInicialModelo(
            id_detalle="DSI000010",
            id_saldo_inicial="SAL000010",
            debito=Decimal("5000000"),
            credito=Decimal("0")
        ),
        DetalleSaldoInicialModelo(
            id_detalle="DSI000011",
            id_saldo_inicial="SAL000010",
            debito=Decimal("0"),
            credito=Decimal("5000000")
        )
    ]
)

print(saldo.convertir_a_diccionario())
print("Partida doble:", saldo.verificar_partida_doble())
print("Diferencia:", saldo.calcular_diferencia_contable())
