from empresas.repositorios.empresa_repositorio import EmpresaRepositorio

try:
    repositorio = EmpresaRepositorio()

    nit = "90012345678"
    nuevo_estado = "INACTIVO"

    resultado = repositorio.cambiar_estado(nit, nuevo_estado)

    if resultado:
        print("Estado de la empresa actualizado correctamente.")
    else:
        print("No se encontró la empresa o no hubo cambios.")

except Exception as error:
    print("Ocurrió un error:")
    print(error)