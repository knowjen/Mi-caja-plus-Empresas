
from empresas.repositorios.saldos_repositorio import SaldoInicialRepositorio


repositorio = SaldoInicialRepositorio()


def probar_consulta(id_saldo, descripcion):
    print("\n" + "=" * 50)
    print(descripcion)
    print("=" * 50)

    try:
        saldo = repositorio.obtener_saldo_inicial_por_id(id_saldo)

        if saldo is None:
            print(f"No se encontró el saldo {id_saldo}.")
            return

        print("Saldo encontrado:")
        print(saldo.convertir_a_diccionario())

        print("\nCantidad de detalles:", len(saldo.detalles))
        print("Total débitos:", saldo.calcular_total_debitos())
        print("Total créditos:", saldo.calcular_total_creditos())
        print("Partida doble:", saldo.verificar_partida_doble())

    except Exception as error:
        print("Error durante la prueba:", error)


# PRUEBA 1: Saldo histórico con un solo detalle.
probar_consulta(
    "SAL000001",
    "PRUEBA 1: SALDO HISTÓRICO"
)


# PRUEBA 2: Saldo con dos detalles.
probar_consulta(
    "SAL000005",
    "PRUEBA 2: SALDO CON DOS DETALLES"
)
