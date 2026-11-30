
from empresas.servicios.empresa_servicio import EmpresaServicio


def probar_obtener_empresa():

    print("\n===== CONSULTAR EMPRESA POR NIT =====")

    servicio = EmpresaServicio()

    # Sesión simulada para las pruebas locales.
    sesion_agw = {
        "id_usuario": "USR000001",
        "rol_en_empresa": "CONTADOR"
    }

    nit = input("Ingrese el NIT de la empresa: ")

    try:
        empresa = servicio.obtener_empresa(
            nit,
            sesion_agw
        )

        print("\nEmpresa encontrada correctamente.")
        print("--------------------------------")

        for campo, valor in empresa.items():
            print(f"{campo}: {valor}")

    except LookupError as error:
        print(f"\nError: {error}")

    except PermissionError as error:
        print(f"\nPermiso denegado: {error}")

    except Exception as error:
        print(f"\nError inesperado: {error}")


if __name__ == "__main__":
    probar_obtener_empresa()
