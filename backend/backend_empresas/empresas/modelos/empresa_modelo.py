from dataclasses import dataclass
from datetime import date, datetime
from typing import Optional


@dataclass
class EmpresaModelo:

    # Identificación
    nit: str
    digito_verificacion: int

    # Información general
    nombre_comercial: str
    razon_social: str
    codigo_actividad_economica: Optional[str]

    # Ubicación
    pais: str
    departamento: str
    ciudad: Optional[str]
    direccion: str

    # Contacto
    telefono: str
    email: Optional[str]

    # Información tributaria
    regimen_fiscal_tributario: Optional[str]
    fecha_inicio_fiscal: Optional[date]
    modo_inicializacion: Optional[str]

    # Configuración de apertura
    apertura_bloqueada: bool

    # Clasificación y estado
    id_clasificacion: Optional[str]
    estado: str

    # Información de registro
    marca_tiempo: Optional[datetime]
    autorizado_por: Optional[str]

    # Representante legal
    representante_legal: str
    numero_identificacion_representante: str

    def to_dict(self):
        """
        Convierte el objeto EmpresaModelo
        en un diccionario.
        """

        datos = {}

        for campo, valor in self.__dict__.items():

            if isinstance(valor, (date, datetime)):
                datos[campo] = valor.isoformat()

            else:
                datos[campo] = valor

        return datos