from empresas.modelos.clasificacion_mipyme_modelo import (
    ClasificacionMiPyMEModelo
)

from conexion import obtener_conexion



class ClasificacionMiPyMERepositorio:

    # ==========================================
    # CONVERSIÓN DE REGISTROS A MODELOS
    # ==========================================

    @staticmethod
    def _convertir_fila_a_modelo(fila: dict) -> ClasificacionMiPyMEModelo:
        return ClasificacionMiPyMEModelo(
            id_clasificacion=str(fila["id_clasificacion"]),
            actividad=fila["actividad"],
            tamano=fila["tamano"],
            tipo_mipyme=fila["tipo_mipyme"],
            ingreso_minimo=fila["ingreso_min"],
            ingreso_maximo=fila["ingreso_max"],
            fecha_inicializacion=fila["fecha_inicializacion"],
            autorizado_por=fila["autorizado_por"] or "sistema"
        )

    # ==========================================
    # LISTAR TODAS LAS CLASIFICACIONES
    # ==========================================

    def listar_todas_clasificaciones(
        self
    ) -> list[ClasificacionMiPyMEModelo]:

        consulta_sql = """
            SELECT
                id_clasificacion,
                actividad,
                tamano,
                tipo_mipyme,
                ingreso_min,
                ingreso_max,
                fecha_inicializacion,
                autorizado_por
            FROM clasificacion_mipyme
            ORDER BY CAST(id_clasificacion AS UNSIGNED) ASC
        """

        conexion = obtener_conexion()
        cursor = None

        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(consulta_sql)

            filas = cursor.fetchall()

            return [
                self._convertir_fila_a_modelo(fila)
                for fila in filas
            ]

        finally:
            if cursor is not None:
                cursor.close()

            conexion.close()

    # ==========================================
    # OBTENER CLASIFICACIONES POR ACTIVIDAD
    # ==========================================

    def listar_por_actividad(
        self,
        actividad: str
    ) -> list[ClasificacionMiPyMEModelo]:

        consulta_sql = """
            SELECT
                id_clasificacion,
                actividad,
                tamano,
                tipo_mipyme,
                ingreso_min,
                ingreso_max,
                fecha_inicializacion,
                autorizado_por
            FROM clasificacion_mipyme
            WHERE UPPER(TRIM(actividad)) = UPPER(TRIM(%s))
            ORDER BY ingreso_min ASC
        """

        conexion = obtener_conexion()
        cursor = None

        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(consulta_sql, (actividad,))

            filas = cursor.fetchall()

            return [
                self._convertir_fila_a_modelo(fila)
                for fila in filas
            ]

        finally:
            if cursor is not None:
                cursor.close()

            conexion.close()

    # ==========================================
    # OBTENER CLASIFICACIÓN POR IDENTIFICADOR
    # ==========================================

    def obtener_clasificacion_por_id(
        self,
        id_clasificacion: str
    ) -> ClasificacionMiPyMEModelo | None:

        consulta_sql = """
            SELECT
                id_clasificacion,
                actividad,
                tamano,
                tipo_mipyme,
                ingreso_min,
                ingreso_max,
                fecha_inicializacion,
                autorizado_por
            FROM clasificacion_mipyme
            WHERE id_clasificacion = %s
            LIMIT 1
        """

        conexion = obtener_conexion()
        cursor = None

        try:
            cursor = conexion.cursor(dictionary=True)
            cursor.execute(
                consulta_sql,
                (str(id_clasificacion).strip(),)
            )

            fila = cursor.fetchone()

            if not fila:
                return None

            return self._convertir_fila_a_modelo(fila)

        finally:
            if cursor is not None:
                cursor.close()

            conexion.close()
