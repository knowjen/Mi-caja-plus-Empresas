
from empresas.repositorios.empresa_repositorio import EmpresaRepositorio


def probar_listar_empresas():

    print("\n===== LISTADO DE EMPRESAS POR USUARIO =====")

    repositorio = EmpresaRepositorio()

    # Identificador de un usuario de prueba existente
    id_usuario = "USR000001"

    empresas = repositorio.obtener_por_usuario(id_usuario)

    if not empresas:
        print("Este usuario no tiene empresas asignadas.")
        return

    print(f"\nUsuario: {id_usuario}")
    print(f"Total de empresas asignadas: {len(empresas)}")

    for empresa in empresas:
        print("--------------------------------")
        print(f"NIT: {empresa['nit']}")
        print(f"Nombre comercial: {empresa['nombre_comercial']}")
        print(f"Razón social: {empresa['razon_social']}")
        print(f"País: {empresa['pais']}")
        print(f"Estado: {empresa['estado']}")


if __name__ == "__main__":
    probar_listar_empresas()
