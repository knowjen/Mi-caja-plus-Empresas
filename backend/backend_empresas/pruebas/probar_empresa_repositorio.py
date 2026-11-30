from empresas.repositorios.empresa_repositorio import EmpresaRepositorio

try:
    repositorio = EmpresaRepositorio()

    id_usuario = "USR000001"
    nit = "901900001"

    print("Probando obtener_por_nit()...")

    empresa = repositorio.obtener_por_nit(nit, id_usuario)

    if empresa:
        print("\nEmpresa encontrada correctamente:")
        print(empresa)
    else:
        print("\nNo se encontró la empresa o el usuario no tiene acceso.")

except Exception as error:
    print("\nOcurrió un error:")
    print(error)