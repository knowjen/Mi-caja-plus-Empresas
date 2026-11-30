
from decimal import Decimal

from conexion import obtener_conexion
from empresas.modelos.saldos_modelo import (
    SaldoInicialModelo,
    DetalleSaldoInicialModelo
)


class SaldoInicialRepositorio:

    def _validar_dos_detalles_nuevos(self, saldo_inicial):
        """
        Verifica que un saldo nuevo tenga:
        - Un detalle de débito.
        - Un detalle de crédito.
        - Partida doble.
        """

        detalles = saldo_inicial.detalles

        if len(detalles) != 2:
            raise ValueError(
                "Un nuevo saldo inicial debe tener exactamente dos detalles."
            )

        total_debitos = saldo_inicial.calcular_total_debitos()
        total_creditos = saldo_inicial.calcular_total_creditos()

        if total_debitos <= Decimal("0.00"):
            raise ValueError("El total de débitos debe ser mayor a cero.")

        if total_creditos <= Decimal("0.00"):
            raise ValueError("El total de créditos debe ser mayor a cero.")

        if not saldo_inicial.verificar_partida_doble():
            raise ValueError(
                "Los débitos y créditos deben tener el mismo valor."
            )

        tiene_debito = any(
            detalle.debito > Decimal("0.00")
            and detalle.credito == Decimal("0.00")
            for detalle in detalles
        )

        tiene_credito = any(
            detalle.credito > Decimal("0.00")
            and detalle.debito == Decimal("0.00")
            for detalle in detalles
        )

        if not tiene_debito or not tiene_credito:
            raise ValueError(
                "Debe existir un detalle de débito y otro de crédito."
            )
            
    
    def crear_saldo_inicial_en_transaccion(
        self,
        conexion,
        cursor,
        nit: str,
        fecha_apertura: str,
        total_debitos: Decimal,
        total_creditos: Decimal
    ) -> dict:
        """
        Inserta la cabecera y los dos detalles utilizando
        una conexión y transacción administradas externamente.

        No realiza commit, rollback ni cierra la conexión.
        """

        nombre_bloqueo = "micajaplus_generacion_saldos"
        bloqueo_adquirido = False

        try:
            # 1. Obtener bloqueo para generar identificadores únicos.
            cursor.execute(
                "SELECT GET_LOCK(%s, 10)",
                (nombre_bloqueo,)
            )

            resultado_bloqueo = cursor.fetchone()

            if not resultado_bloqueo or resultado_bloqueo[0] != 1:
                raise TimeoutError(
                    "No fue posible reservar los identificadores del saldo inicial."
                )

            bloqueo_adquirido = True

            # 2. Obtener el último identificador SAL.
            cursor.execute("""
                SELECT COALESCE(
                    MAX(CAST(SUBSTRING(id_saldo_inicial, 4) AS UNSIGNED)),
                    0
                )
                FROM saldos_iniciales
                WHERE id_saldo_inicial REGEXP '^SAL[0-9]{6}$'
            """)

            ultimo_saldo = int(cursor.fetchone()[0] or 0)

            # 3. Obtener el último identificador DSI.
            cursor.execute("""
                SELECT COALESCE(
                    MAX(CAST(SUBSTRING(id_detalle, 4) AS UNSIGNED)),
                    0
                )
                FROM detalles_saldos_iniciales
                WHERE id_detalle REGEXP '^DSI[0-9]{6}$'
            """)

            ultimo_detalle = int(cursor.fetchone()[0] or 0)

            # 4. Comprobar límites de identificadores.
            if ultimo_saldo >= 999999:
                raise ValueError(
                    "Se alcanzó el límite de identificadores de saldos iniciales."
                )

            if ultimo_detalle >= 999998:
                raise ValueError(
                    "No hay suficientes identificadores para los detalles."
                )

            # 5. Generar identificadores.
            id_saldo = f"SAL{ultimo_saldo + 1:06d}"

            id_detalle_debito = f"DSI{ultimo_detalle + 1:06d}"
            id_detalle_credito = f"DSI{ultimo_detalle + 2:06d}"

            # 6. Insertar cabecera.
            cursor.execute("""
                INSERT INTO saldos_iniciales (
                    id_saldo_inicial,
                    nit,
                    fecha_apertura,
                    total_debitos,
                    total_creditos,
                    estado
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                id_saldo,
                nit,
                fecha_apertura,
                total_debitos,
                total_creditos,
                "ACTIVO"
            ))

            # 7. Insertar detalle del débito.
            cursor.execute("""
                INSERT INTO detalles_saldos_iniciales (
                    id_detalle,
                    id_saldo_inicial,
                    debito,
                    credito
                )
                VALUES (%s, %s, %s, %s)
            """, (
                id_detalle_debito,
                id_saldo,
                total_debitos,
                Decimal("0.00")
            ))

            # 8. Insertar detalle del crédito.
            cursor.execute("""
                INSERT INTO detalles_saldos_iniciales (
                    id_detalle,
                    id_saldo_inicial,
                    debito,
                    credito
                )
                VALUES (%s, %s, %s, %s)
            """, (
                id_detalle_credito,
                id_saldo,
                Decimal("0.00"),
                total_creditos
            ))

            # 9. Devolver información sin confirmar la transacción.
            return {
                "id_saldo_inicial": id_saldo,
                "nit": nit,
                "fecha_apertura": str(fecha_apertura),
                "total_debitos": float(total_debitos),
                "total_creditos": float(total_creditos),
                "estado": "ACTIVO",
                "detalles": [
                    {
                        "id_detalle": id_detalle_debito,
                        "debito": float(total_debitos),
                        "credito": 0.0
                    },
                    {
                        "id_detalle": id_detalle_credito,
                        "debito": 0.0,
                        "credito": float(total_creditos)
                    }
                ]
            }

        finally:
            # El bloqueo se libera, pero la conexión permanece abierta.
            if bloqueo_adquirido:
                cursor.execute(
                    "SELECT RELEASE_LOCK(%s)",
                    (nombre_bloqueo,)
                )
                cursor.fetchone()

    
    
    def crear_saldo_inicial_consecutivo(
        self,
        nit: str,
        fecha_apertura: str,
        total_debitos: Decimal,
        total_creditos: Decimal
    ) -> dict:
        """
        Genera los identificadores consecutivos e inserta
        la cabecera y sus dos detalles en una transacción.
        """

        conexion = None
        cursor = None

        nombre_bloqueo = "micajaplus_generacion_saldos"
        bloqueo_adquirido = False

        try:
            conexion = obtener_conexion()
            cursor = conexion.cursor()

            # 1. Adquirir bloqueo para evitar IDs duplicados.
            cursor.execute(
                "SELECT GET_LOCK(%s, 10)",
                (nombre_bloqueo,)
            )

            resultado_bloqueo = cursor.fetchone()

            if not resultado_bloqueo or resultado_bloqueo[0] != 1:
                raise RuntimeError(
                    "No fue posible obtener el bloqueo para generar los identificadores."
                )

            bloqueo_adquirido = True

            # 2. Iniciar transacción.
            conexion.start_transaction()

            # 3. Consultar el último identificador SAL.
            cursor.execute("""
                SELECT COALESCE(
                    MAX(CAST(SUBSTRING(id_saldo_inicial, 4) AS UNSIGNED)),
                    0
                )
                FROM saldos_iniciales
                WHERE id_saldo_inicial REGEXP '^SAL[0-9]{6}$'
            """)

            ultimo_saldo = int(cursor.fetchone()[0] or 0)

            # 4. Consultar el último identificador DSI.
            cursor.execute("""
                SELECT COALESCE(
                    MAX(CAST(SUBSTRING(id_detalle, 4) AS UNSIGNED)),
                    0
                )
                FROM detalles_saldos_iniciales
                WHERE id_detalle REGEXP '^DSI[0-9]{6}$'
            """)

            ultimo_detalle = int(cursor.fetchone()[0] or 0)

            # 5. Comprobar que no se supere la capacidad del identificador.
            if ultimo_saldo >= 999999:
                raise ValueError(
                    "Se alcanzó el límite de identificadores de saldos iniciales."
                )

            if ultimo_detalle >= 999998:
                raise ValueError(
                    "No hay suficientes identificadores disponibles para los detalles."
                )

            # 6. Generar identificadores.
            id_saldo = f"SAL{ultimo_saldo + 1:06d}"

            id_detalle_debito = f"DSI{ultimo_detalle + 1:06d}"
            id_detalle_credito = f"DSI{ultimo_detalle + 2:06d}"

            # 7. Insertar cabecera.
            cursor.execute("""
                INSERT INTO saldos_iniciales (
                    id_saldo_inicial,
                    nit,
                    fecha_apertura,
                    total_debitos,
                    total_creditos,
                    estado
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                id_saldo,
                nit,
                fecha_apertura,
                total_debitos,
                total_creditos,
                "ACTIVO"
            ))

            # 8. Insertar detalle del débito.
            cursor.execute("""
                INSERT INTO detalles_saldos_iniciales (
                    id_detalle,
                    id_saldo_inicial,
                    debito,
                    credito
                )
                VALUES (%s, %s, %s, %s)
            """, (
                id_detalle_debito,
                id_saldo,
                total_debitos,
                Decimal("0.00")
            ))

            # 9. Insertar detalle del crédito.
            cursor.execute("""
                INSERT INTO detalles_saldos_iniciales (
                    id_detalle,
                    id_saldo_inicial,
                    debito,
                    credito
                )
                VALUES (%s, %s, %s, %s)
            """, (
                id_detalle_credito,
                id_saldo,
                Decimal("0.00"),
                total_creditos
            ))

            # 10. Confirmar las tres inserciones.
            conexion.commit()

            return {
                "id_saldo_inicial": id_saldo,
                "nit": nit,
                "fecha_apertura": str(fecha_apertura),
                "total_debitos": float(total_debitos),
                "total_creditos": float(total_creditos),
                "estado": "ACTIVO",
                "detalles": [
                    {
                        "id_detalle": id_detalle_debito,
                        "debito": float(total_debitos),
                        "credito": 0.0
                    },
                    {
                        "id_detalle": id_detalle_credito,
                        "debito": 0.0,
                        "credito": float(total_creditos)
                    }
                ]
            }

        except Exception:
            if conexion:
                try:
                    conexion.rollback()
                except Exception:
                    pass

            raise

        finally:
            if cursor:
                try:
                    cursor.close()
                except Exception:
                    pass

            if bloqueo_adquirido and conexion:
                try:
                    cursor_liberacion = conexion.cursor()
                    cursor_liberacion.execute(
                        "SELECT RELEASE_LOCK(%s)",
                        (nombre_bloqueo,)
                    )
                    cursor_liberacion.fetchone()
                    cursor_liberacion.close()
                except Exception:
                    pass

            if conexion:
                try:
                    conexion.close()
                except Exception:
                    pass


    def crear_saldo_inicial_atomico(
        self,
        saldo_inicial: SaldoInicialModelo
    ) -> bool:

        self._validar_dos_detalles_nuevos(saldo_inicial)

        consulta_cabecera = """
            INSERT INTO saldos_iniciales (
                id_saldo_inicial,
                nit,
                fecha_apertura,
                total_debitos,
                total_creditos,
                estado
            ) VALUES (%s, %s, %s, %s, %s, %s)
        """

        consulta_detalle = """
            INSERT INTO detalles_saldos_iniciales (
                id_detalle,
                id_saldo_inicial,
                debito,
                credito
            ) VALUES (%s, %s, %s, %s)
        """

        conexion = obtener_conexion()
        cursor = None

        try:
            conexion.start_transaction()
            cursor = conexion.cursor()

            cursor.execute(
                consulta_cabecera,
                (
                    saldo_inicial.id_saldo_inicial,
                    saldo_inicial.nit,
                    saldo_inicial.fecha_apertura,
                    saldo_inicial.calcular_total_debitos(),
                    saldo_inicial.calcular_total_creditos(),
                    saldo_inicial.estado
                )
            )

            for detalle in saldo_inicial.detalles:
                cursor.execute(
                    consulta_detalle,
                    (
                        detalle.id_detalle,
                        detalle.id_saldo_inicial,
                        detalle.debito,
                        detalle.credito
                    )
                )

            conexion.commit()
            return True

        except Exception:
            conexion.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()

    def _construir_modelo_desde_consulta(
        self,
        cursor,
        cabecera
    ) -> SaldoInicialModelo | None:

        if not cabecera:
            return None

        consulta_detalles = """
            SELECT
                id_detalle,
                id_saldo_inicial,
                debito,
                credito
            FROM detalles_saldos_iniciales
            WHERE id_saldo_inicial = %s
            ORDER BY id_detalle ASC
        """

        cursor.execute(
            consulta_detalles,
            (cabecera["id_saldo_inicial"],)
        )

        filas_detalles = cursor.fetchall()

        detalles_modelo = [
            DetalleSaldoInicialModelo(
                id_detalle=fila["id_detalle"],
                id_saldo_inicial=fila["id_saldo_inicial"],
                debito=fila["debito"],
                credito=fila["credito"]
            )
            for fila in filas_detalles
        ]

        return SaldoInicialModelo(
            id_saldo_inicial=cabecera["id_saldo_inicial"],
            nit=cabecera["nit"],
            fecha_apertura=str(cabecera["fecha_apertura"]),
            detalles=detalles_modelo,
            estado=cabecera["estado"]
        )

    def obtener_saldo_inicial_por_nit(
        self,
        nit: str
    ) -> SaldoInicialModelo | None:

        consulta_cabecera = """
            SELECT
                id_saldo_inicial,
                nit,
                fecha_apertura,
                estado
            FROM saldos_iniciales
            WHERE nit = %s
              AND estado = 'ACTIVO'
            LIMIT 1
        """

        conexion = obtener_conexion()
        cursor = None

        try:
            cursor = conexion.cursor(dictionary=True)

            cursor.execute(
                consulta_cabecera,
                (nit.strip(),)
            )

            cabecera = cursor.fetchone()

            return self._construir_modelo_desde_consulta(
                cursor,
                cabecera
            )

        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()

    def obtener_saldo_inicial_por_id(
        self,
        id_saldo_inicial: str
    ) -> SaldoInicialModelo | None:

        consulta_cabecera = """
            SELECT
                id_saldo_inicial,
                nit,
                fecha_apertura,
                estado
            FROM saldos_iniciales
            WHERE id_saldo_inicial = %s
            LIMIT 1
        """

        conexion = obtener_conexion()
        cursor = None

        try:
            cursor = conexion.cursor(dictionary=True)

            cursor.execute(
                consulta_cabecera,
                (id_saldo_inicial.strip(),)
            )

            cabecera = cursor.fetchone()

            return self._construir_modelo_desde_consulta(
                cursor,
                cabecera
            )

        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()

    def reemplazar_detalles_saldo_inicial(
        self,
        saldo_inicial: SaldoInicialModelo
    ) -> bool:

        self._validar_dos_detalles_nuevos(saldo_inicial)

        conexion = obtener_conexion()
        cursor = None

        try:
            conexion.start_transaction()
            cursor = conexion.cursor()

            cursor.execute(
                """
                DELETE FROM detalles_saldos_iniciales
                WHERE id_saldo_inicial = %s
                """,
                (saldo_inicial.id_saldo_inicial,)
            )

            consulta_detalle = """
                INSERT INTO detalles_saldos_iniciales (
                    id_detalle,
                    id_saldo_inicial,
                    debito,
                    credito
                ) VALUES (%s, %s, %s, %s)
            """

            for detalle in saldo_inicial.detalles:
                cursor.execute(
                    consulta_detalle,
                    (
                        detalle.id_detalle,
                        detalle.id_saldo_inicial,
                        detalle.debito,
                        detalle.credito
                    )
                )

            cursor.execute(
                """
                UPDATE saldos_iniciales
                SET fecha_apertura = %s,
                    total_debitos = %s,
                    total_creditos = %s
                WHERE id_saldo_inicial = %s
                """,
                (
                    saldo_inicial.fecha_apertura,
                    saldo_inicial.calcular_total_debitos(),
                    saldo_inicial.calcular_total_creditos(),
                    saldo_inicial.id_saldo_inicial
                )
            )

            conexion.commit()
            return True

        except Exception:
            conexion.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()

    def consolidar_totales_saldo_inicial(
        self,
        id_saldo_inicial: str,
        total_debitos: Decimal,
        total_creditos: Decimal
    ) -> bool:

        consulta_sql = """
            UPDATE saldos_iniciales
            SET total_debitos = %s,
                total_creditos = %s
            WHERE id_saldo_inicial = %s
        """

        conexion = obtener_conexion()
        cursor = None

        try:
            cursor = conexion.cursor()

            cursor.execute(
                consulta_sql,
                (
                    total_debitos,
                    total_creditos,
                    id_saldo_inicial.strip()
                )
            )

            conexion.commit()
            return cursor.rowcount > 0

        except Exception:
            conexion.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()

    def eliminar_saldo_inicial_borrador(
        self,
        id_saldo_inicial: str
    ) -> bool:

        conexion = obtener_conexion()
        cursor = None

        try:
            conexion.start_transaction()
            cursor = conexion.cursor()

            cursor.execute(
                """
                DELETE FROM detalles_saldos_iniciales
                WHERE id_saldo_inicial = %s
                """,
                (id_saldo_inicial.strip(),)
            )

            cursor.execute(
                """
                DELETE FROM saldos_iniciales
                WHERE id_saldo_inicial = %s
                """,
                (id_saldo_inicial.strip(),)
            )

            eliminado = cursor.rowcount > 0

            conexion.commit()
            return eliminado

        except Exception:
            conexion.rollback()
            raise

        finally:
            if cursor is not None:
                cursor.close()
            conexion.close()
