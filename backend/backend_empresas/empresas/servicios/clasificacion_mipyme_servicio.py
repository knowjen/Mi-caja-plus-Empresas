
from decimal import Decimal, InvalidOperation

from empresas.modelos.excepciones_dominio import ExcepcionDominio
from empresas.repositorios.clasificacion_mipyme_repositorio import (
    ClasificacionMiPyMERepositorio
)


class ClasificacionMiPyMEServicio:

    # ==========================================
    # RANGOS LEGALES MÁXIMOS PARA MEDIANA EMPRESA
    # ==========================================

    LIMITES_MEDIANA_EMPRESA = {
        "MANUFACTURA": Decimal("59512000000.00"),
        "SERVICIOS": Decimal("16554000000.00"),
        "COMERCIO": Decimal("74047000000.00")
    }

    # Identificadores originales que utilizaremos
    # como referencia para cada sector económico.

    CLASIFICACIONES_OFICIALES = {
        "MANUFACTURA": {"1", "2", "3"},
        "SERVICIOS": {"4", "5", "6"},
        "COMERCIO": {"7", "8", "9"}
    }

    def __init__(self, repositorio=None):
        self.repositorio = (
            repositorio
            if repositorio is not None
            else ClasificacionMiPyMERepositorio()
        )

    # ==========================================
    # VALIDACIÓN Y NORMALIZACIÓN DE DATOS
    # ==========================================

    @staticmethod
    def _normalizar_actividad(actividad: str) -> str:

        if not isinstance(actividad, str) or not actividad.strip():
            raise ExcepcionDominio(
                "Debe seleccionar una actividad económica."
            )

        actividad_limpia = actividad.strip().upper()

        if actividad_limpia not in (
            "MANUFACTURA",
            "SERVICIOS",
            "COMERCIO"
        ):
            raise ExcepcionDominio(
                "La actividad económica seleccionada no es válida."
            )

        return actividad_limpia

    @staticmethod
    def _convertir_ingreso(valor, nombre_campo: str) -> Decimal:

        if valor is None or isinstance(valor, bool):
            raise ExcepcionDominio(
                f"El campo {nombre_campo} debe contener un valor numérico."
            )

        try:
            ingreso = Decimal(str(valor).strip())

            if not ingreso.is_finite():
                raise InvalidOperation

            ingreso = ingreso.quantize(Decimal("0.01"))

        except (InvalidOperation, ValueError):
            raise ExcepcionDominio(
                f"El campo {nombre_campo} no contiene un valor numérico válido."
            )

        if ingreso < Decimal("0.00"):
            raise ExcepcionDominio(
                f"El campo {nombre_campo} no puede ser negativo."
            )

        return ingreso

    # ==========================================
    # CLASIFICACIÓN DE LA EMPRESA
    # ==========================================

    def clasificar_intervalo(
        self,
        actividad: str,
        ingreso_minimo,
        ingreso_maximo
    ) -> dict:

        # 1. Validar actividad económica.

        actividad = self._normalizar_actividad(actividad)

        # 2. Validar ingresos.

        minimo = self._convertir_ingreso(
            ingreso_minimo,
            "ingreso_minimo"
        )

        maximo = self._convertir_ingreso(
            ingreso_maximo,
            "ingreso_maximo"
        )

        if minimo > maximo:
            raise ExcepcionDominio(
                "El ingreso mínimo no puede superar al ingreso máximo."
            )

        # 3. Obtener límite legal del sector.

        limite_mediana = self.LIMITES_MEDIANA_EMPRESA[actividad]

        # 4. Comprobar si ambos ingresos superan
        # el límite legal de mediana empresa.

        if minimo > limite_mediana:

            return {
                "id_clasificacion": None,
                "actividad": actividad,
                "tamano": "Grande",
                "tipo_mipyme": "Gran Empresa",
                "ingreso_minimo": minimo,
                "ingreso_maximo": maximo,
                "es_gran_empresa": True
            }

        # 5. Si solamente el máximo supera el límite,
        # el intervalo atraviesa el límite de mediana.

        if maximo > limite_mediana:
            raise ExcepcionDominio(
                "El intervalo de ingresos supera el límite de "
                "mediana empresa. Los dos valores deben pertenecer "
                "a la misma clasificación."
            )

        # 6. Consultar los rangos del sector en MariaDB.

        clasificaciones = self.repositorio.listar_por_actividad(
            actividad
        )

        # 7. Conservar únicamente los registros oficiales
        # correspondientes a la actividad económica solicitada.

        ids_oficiales = self.CLASIFICACIONES_OFICIALES[actividad]

        clasificaciones = [
            clasificacion
            for clasificacion in clasificaciones
            if (
                str(clasificacion.id_clasificacion) in ids_oficiales
                and clasificacion.actividad.strip().upper() == actividad
            )
        ]

        # 8. Buscar un rango que contenga ambos ingresos.

        coincidencias = [
            clasificacion
            for clasificacion in clasificaciones
            if clasificacion.contiene_intervalo(minimo, maximo)
        ]

        if not coincidencias:
            raise ExcepcionDominio(
                "Los ingresos mínimo y máximo no pertenecen "
                "al mismo rango de clasificación."
            )

        # 9. Si existe coincidencia en un límite compartido,
        # preferimos el rango cuyo ingreso mínimo sea mayor.

        coincidencias.sort(
            key=lambda clasificacion: clasificacion.ingreso_minimo,
            reverse=True
        )

        clasificacion_seleccionada = coincidencias[0]

        # 10. Preparar respuesta.

        resultado = clasificacion_seleccionada.convertir_a_diccionario()

        resultado.update({
            "ingreso_minimo": minimo,
            "ingreso_maximo": maximo,
            "es_gran_empresa": False
        })

        return resultado
