from datetime import date
from empresas.modelos.empresa_modelo import EmpresaModelo
from empresas.repositorios.empresa_repositorio import EmpresaRepositorio

try:
    repositorio = EmpresaRepositorio()

    empresa = EmpresaModelo(
        nit="90012345678",
        digito_verificacion=5,
        nombre_comercial="Viva el sena",
        razon_social="Viva el sena S.A.S.",
        codigo_actividad_economica="6201",
        pais="Colombia",
        departamento="Valle del Cauca",
        ciudad="Buga",
        direccion="Calle 10 # 15-20",
        telefono="3001234567",
        email="prueba@empresa.com",
        regimen_fiscal_tributario="ORDINARIO",
        fecha_inicio_fiscal=date(2026, 1, 1),
        modo_inicializacion="EN_BLANCO",
        apertura_bloqueada=False,
        id_clasificacion=None,
        estado="ACTIVO",
        marca_tiempo=None,
        autorizado_por=None,
        representante_legal="Representante de Prueba",
        numero_identificacion_representante="123456789"
    )

    resultado = repositorio.crear(empresa)

    if resultado:
        print("Empresa creada correctamente.")
    else:
        print("No se pudo crear la empresa.")

except Exception as error:
    print("Ocurrió un error:")
    print(error)