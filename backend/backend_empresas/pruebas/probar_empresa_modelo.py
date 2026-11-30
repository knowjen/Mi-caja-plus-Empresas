from empresas.modelos.empresa_modelo import EmpresaModelo


empresa = EmpresaModelo(
    nit="90012345678",
    digito_verificacion=5,
    nombre_comercial="Empresa de prueba",
    razon_social="Empresa de prueba S.A.S.",
    codigo_actividad_economica="6201",
    pais="Colombia",
    departamento="Valle del Cauca",
    ciudad="Buga",
    direccion="Calle 10 # 5-20",
    telefono="3001234567",
    email="empresa@ejemplo.com",
    regimen_fiscal_tributario="ORDINARIO",
    fecha_inicio_fiscal=None,
    modo_inicializacion="EN_BLANCO",
    apertura_bloqueada=False,
    id_clasificacion=None,
    estado="ACTIVO",
    marca_tiempo=None,
    autorizado_por=None,
    representante_legal="Representante de prueba",
    numero_identificacion_representante="1234567890"
)

print(empresa.to_dict())