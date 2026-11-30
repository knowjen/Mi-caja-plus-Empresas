from conexion import obtener_conexion

from empresas.repositorios.saldos_repositorio import (
    SaldoInicialRepositorio
)


class EmpresaRepositorio:
    
    def obtener_todas():
        conexion = obtener_conexion()

        if conexion is None:
            return []

        cursor = None

        try:
            cursor = conexion.cursor(dictionary=True)

            consulta = """
                SELECT *
                FROM empresas
                ORDER BY nombre_comercial ASC
            """

            cursor.execute(consulta)
            resultados = cursor.fetchall()

            return resultados

        except Exception as error:
            print(f"Error al listar empresas: {error}")
            return []

        finally:
            if cursor:
                cursor.close()

            conexion.close()

    
    def obtener_por_usuario(self, id_usuario):
        """
        Obtiene las empresas asociadas activamente
        al usuario con el rol de CONTADOR.
        """

        conexion = obtener_conexion()

        if conexion is None:
            raise ConnectionError(
                "No fue posible conectar con la base de datos"
            )

        cursor = None

        try:
            cursor = conexion.cursor(dictionary=True)

            sql = """
                SELECT e.*
                FROM empresas e
                INNER JOIN usuarios_empresas ue
                ON e.nit = ue.nit
                WHERE ue.id_usuario = %s
                AND ue.estado = 'ACTIVO'
                AND ue.rol = 'CONTADOR'
                ORDER BY e.nombre_comercial ASC
            """

            cursor.execute(sql, (id_usuario,))

            return cursor.fetchall()

        finally:
            if cursor:
                cursor.close()
            conexion.close()


    def obtener_por_nit(self, nit, id_usuario):
        """
        Obtiene una empresa únicamente si
        el usuario está asociado a ella.
        """

        conexion = obtener_conexion()

        if conexion is None:
            raise ConnectionError("No fue posible conectar con la base de datos")

        cursor = None

        try:
            cursor = conexion.cursor(dictionary=True)

            sql = """
                SELECT e.*
                FROM empresas e
                INNER JOIN usuarios_empresas ue
                    ON e.nit = ue.nit
                WHERE e.nit = %s
                  AND ue.id_usuario = %s
                  AND ue.estado = 'ACTIVO'
                LIMIT 1
            """

            cursor.execute(sql, (nit, id_usuario))

            return cursor.fetchone()

        finally:
            if cursor:
                cursor.close()
            conexion.close()
            

    def _generar_id_usuario_empresa(self, conexion):
                cursor_lectura = None

                try:
                    cursor_lectura = conexion.cursor(buffered=True)

                    sql = """
                        SELECT id_usuario_empresa
                        FROM usuarios_empresas
                        WHERE id_usuario_empresa REGEXP '^UEM[0-9]{6}$'
                        ORDER BY CAST(SUBSTRING(id_usuario_empresa, 4) AS UNSIGNED) DESC
                        LIMIT 1
                    """

                    cursor_lectura.execute(sql)
                    resultado = cursor_lectura.fetchone()

                    if resultado:
                        ultimo_id = resultado[0]
                        ultimo_numero = int(ultimo_id[3:])
                    else:
                        ultimo_numero = 0

                    siguiente_numero = ultimo_numero + 1

                    if siguiente_numero > 999999:
                        raise ValueError(
                            "Se alcanzó el límite de identificadores UEM."
                        )

                    return f"UEM{siguiente_numero:06d}"

                finally:
                    if cursor_lectura is not None:
                        cursor_lectura.close()
                        


    def obtener_clasificacion_mipyme(self, actividad, ingresos):
        """
        Busca la clasificación MiPyME correspondiente
        al sector económico y los ingresos anuales.

        Para nuevas empresas utiliza los registros originales
        (fecha_inicializacion IS NULL).
        """

        conexion = obtener_conexion()

        if conexion is None:
            raise ConnectionError(
                "No fue posible conectar con la base de datos."
            )

        cursor = None

        try:
            cursor = conexion.cursor(dictionary=True)

            sql = """
                SELECT
                    id_clasificacion,
                    actividad,
                    tamano,
                    ingreso_min,
                    ingreso_max
                FROM clasificacion_mipyme
                WHERE actividad = %s
                AND fecha_inicializacion IS NULL
                AND ingreso_min <= %s
                AND (
                        ingreso_max IS NULL
                        OR ingreso_max >= %s
                )
                ORDER BY ingreso_min DESC
                LIMIT 1
            """

            cursor.execute(
                sql,
                (actividad, ingresos, ingresos)
            )

            return cursor.fetchone()

        finally:
            if cursor is not None:
                cursor.close()

            conexion.close()
    


    
    def crear_con_asociacion(
        self,
        empresa,
        id_usuario,
        datos_saldo=None
    ):
        """
        Crea la empresa, asocia al usuario como CONTADOR
        y, si corresponde, registra su saldo inicial.

        Todas las operaciones se realizan en una sola
        transacción de base de datos.
        """

        conexion = obtener_conexion()

        if conexion is None:
            raise ConnectionError(
                "No se pudo conectar con la base de datos."
            )

        cursor = None

        bloqueo_uem = False
        etapa = "Inicializando creación"

        try:
            cursor = conexion.cursor(buffered=True)

            # 1. Iniciar transacción.
            conexion.start_transaction()

            # 2. Obtener bloqueo para generar identificadores UEM.
            etapa = "Obteniendo bloqueo UEM"

            cursor.execute(
                "SELECT GET_LOCK('micajaplus_generacion_uem', 10)"
            )

            resultado_bloqueo = cursor.fetchone()

            if not resultado_bloqueo or resultado_bloqueo[0] != 1:
                raise TimeoutError(
                    "No fue posible reservar un identificador UEM."
                )

            bloqueo_uem = True

            # 3. Generar identificador UEM.
            etapa = "Generando identificador UEM"

            id_usuario_empresa = self._generar_id_usuario_empresa(
                conexion
            )

            # 4. Insertar empresa.
            etapa = "Insertando empresa"

            sql_empresa = """
                INSERT INTO empresas (
                    nit, digito_verificacion, nombre_comercial,
                    razon_social, codigo_actividad_economica,
                    pais, departamento, ciudad, direccion,
                    telefono, email, regimen_fiscal_tributario,
                    fecha_inicio_fiscal, modo_inicializacion,
                    apertura_bloqueada, id_clasificacion,
                    estado, autorizado_por, representante_legal,
                    numero_identificacion_representante
                ) VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s
                )
            """

            valores_empresa = (
                empresa.nit,
                empresa.digito_verificacion,
                empresa.nombre_comercial,
                empresa.razon_social,
                empresa.codigo_actividad_economica,
                empresa.pais,
                empresa.departamento,
                empresa.ciudad,
                empresa.direccion,
                empresa.telefono,
                empresa.email,
                empresa.regimen_fiscal_tributario,
                empresa.fecha_inicio_fiscal,
                empresa.modo_inicializacion,
                empresa.apertura_bloqueada,
                empresa.id_clasificacion,
                empresa.estado,
                empresa.autorizado_por,
                empresa.representante_legal,
                empresa.numero_identificacion_representante
            )

            cursor.execute(sql_empresa, valores_empresa)

            # 5. Asociar usuario como CONTADOR.
            etapa = "Creando asociación del usuario"

            sql_asociacion = """
                INSERT INTO usuarios_empresas (
                    id_usuario_empresa,
                    id_usuario,
                    nit,
                    rol,
                    estado
                ) VALUES (%s, %s, %s, %s, %s)
            """

            cursor.execute(
                sql_asociacion,
                (
                    id_usuario_empresa,
                    id_usuario,
                    empresa.nit,
                    "CONTADOR",
                    "ACTIVO"
                )
            )

            # 6. Crear saldo inicial si el modo lo requiere.
            resultado_saldo = None

            if empresa.modo_inicializacion == "CON_SALDOS":

                etapa = "Validando datos del saldo inicial"

                if not isinstance(datos_saldo, dict):
                    raise ValueError(
                        "Se requieren los datos del saldo inicial."
                    )

                if (
                    "total_debitos" not in datos_saldo
                    or "total_creditos" not in datos_saldo
                ):
                    raise ValueError(
                        "Faltan los totales de débitos y créditos."
                    )

                etapa = "Creando saldo inicial"

                repositorio_saldos = SaldoInicialRepositorio()

                resultado_saldo = (
                    repositorio_saldos.crear_saldo_inicial_en_transaccion(
                        conexion=conexion,
                        cursor=cursor,
                        nit=empresa.nit,
                        fecha_apertura=empresa.fecha_inicio_fiscal,
                        total_debitos=datos_saldo["total_debitos"],
                        total_creditos=datos_saldo["total_creditos"]
                    )
                )

            elif empresa.modo_inicializacion == "EN_BLANCO":

                if datos_saldo is not None:
                    raise ValueError(
                        "Una empresa EN_BLANCO no debe recibir saldos iniciales."
                    )

            else:
                raise ValueError(
                    "El modo de inicialización de la empresa no es válido."
                )

            # 7. Confirmar todas las operaciones.
            etapa = "Confirmando transacción"

            conexion.commit()

            return {
                "ok": True,
                "id_usuario_empresa": id_usuario_empresa,
                "saldo_inicial": resultado_saldo
            }

        except Exception as error:

            print(f"ERROR EN ETAPA: {etapa}")
            print(f"DETALLE DEL ERROR: {error}")

            try:
                conexion.rollback()
            except Exception:
                pass

            raise

        finally:

            # 8. Liberar bloqueo UEM.
            if cursor is not None:

                if bloqueo_uem:
                    try:
                        cursor.execute(
                            "SELECT RELEASE_LOCK('micajaplus_generacion_uem')"
                        )
                        cursor.fetchone()
                    except Exception:
                        pass

                cursor.close()

            # 9. Cerrar conexión.
            conexion.close()


    
    def actualizar(self, empresa):
        """
        Actualiza la información de una empresa.
        El NIT se utiliza como identificador y no se modifica.
        """

        conexion = obtener_conexion()

        if conexion is None:
            raise ConnectionError("No fue posible conectar con la base de datos")

        cursor = None

        try:
            cursor = conexion.cursor()

            sql = """
                UPDATE empresas
                SET
                    digito_verificacion = %s,
                    nombre_comercial = %s,
                    razon_social = %s,
                    codigo_actividad_economica = %s,
                    pais = %s,
                    departamento = %s,
                    ciudad = %s,
                    direccion = %s,
                    telefono = %s,
                    email = %s,
                    regimen_fiscal_tributario = %s,
                    fecha_inicio_fiscal = %s,
                    modo_inicializacion = %s,
                    apertura_bloqueada = %s,
                    id_clasificacion = %s,
                    estado = %s,
                    autorizado_por = %s,
                    representante_legal = %s,
                    numero_identificacion_representante = %s
                WHERE nit = %s
            """

            datos = (
                empresa.digito_verificacion,
                empresa.nombre_comercial,
                empresa.razon_social,
                empresa.codigo_actividad_economica,
                empresa.pais,
                empresa.departamento,
                empresa.ciudad,
                empresa.direccion,
                empresa.telefono,
                empresa.email,
                empresa.regimen_fiscal_tributario,
                empresa.fecha_inicio_fiscal,
                empresa.modo_inicializacion,
                empresa.apertura_bloqueada,
                empresa.id_clasificacion,
                empresa.estado,
                empresa.autorizado_por,
                empresa.representante_legal,
                empresa.numero_identificacion_representante,
                empresa.nit
            )

            cursor.execute(sql, datos)
            conexion.commit()

            return cursor.rowcount > 0

        except Exception:
            conexion.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            conexion.close()

    def cambiar_estado(self, nit, estado):
        """
        Cambia el estado de una empresa.
        """

        conexion = obtener_conexion()

        if conexion is None:
            raise ConnectionError("No fue posible conectar con la base de datos")

        cursor = None

        try:
            cursor = conexion.cursor()

            sql = """
                UPDATE empresas
                SET estado = %s
                WHERE nit = %s
            """

            cursor.execute(sql, (estado, nit))
            conexion.commit()

            return cursor.rowcount > 0

        except Exception:
            conexion.rollback()
            raise

        finally:
            if cursor:
                cursor.close()
            conexion.close()