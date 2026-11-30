
from decimal import Decimal, InvalidOperation

from empresas.repositorios.saldos_repositorio import (
    SaldoInicialRepositorio
)


class SaldoInicialServicio:
    
    @staticmethod
    def validar_totales(total_debitos, total_creditos) -> dict:
        """
        Valida los totales del saldo inicial sin guardarlos
        en la base de datos.
        """

        try:
            debitos = Decimal(str(total_debitos)).quantize(
                Decimal("0.01")
            )

            creditos = Decimal(str(total_creditos)).quantize(
                Decimal("0.01")
            )

            if not debitos.is_finite() or not creditos.is_finite():
                raise ValueError(
                    "Los valores contables deben ser finitos."
                )

            if debitos <= Decimal("0.00"):
                raise ValueError(
                    "El total de débitos debe ser mayor que cero."
                )

            if creditos <= Decimal("0.00"):
                raise ValueError(
                    "El total de créditos debe ser mayor que cero."
                )

            if debitos != creditos:
                raise ValueError(
                    "Los débitos y créditos deben ser iguales "
                    "para cumplir con la partida doble."
                )

            return {
                "ok": True,
                "datos": {
                    "total_debitos": debitos,
                    "total_creditos": creditos
                }
            }

        except (InvalidOperation, ValueError) as error:
            return {
                "ok": False,
                "error": str(error)
            }


    @staticmethod
    def crear_saldo_inicial(
        nit: str,
        fecha_apertura: str,
        total_debitos,
        total_creditos
    ) -> dict:
        """
        Valida y solicita la creación de un saldo inicial.

        La fecha de apertura debe corresponder a
        empresas.fecha_inicio_fiscal.
        """

        try:
            # 1. Validar y normalizar el NIT.
            nit = str(nit).strip()

            if not nit.isdigit() or not (1 <= len(nit) <= 11):
                raise ValueError("El NIT proporcionado no es válido.")

            # 2. Validar la fecha de apertura.
            fecha_apertura = str(fecha_apertura).strip()

            if not fecha_apertura:
                raise ValueError(
                    "La fecha de apertura es obligatoria."
                )

            # 3. Convertir los valores contables a Decimal.
            try:
                debitos = Decimal(str(total_debitos)).quantize(
                    Decimal("0.01")
                )

                creditos = Decimal(str(total_creditos)).quantize(
                    Decimal("0.01")
                )

            except (InvalidOperation, ValueError):
                raise ValueError(
                    "Los débitos y créditos deben ser valores numéricos válidos."
                )

            # 4. Verificar que los valores sean finitos.
            if not debitos.is_finite() or not creditos.is_finite():
                raise ValueError(
                    "Los valores contables deben ser finitos."
                )

            # 5. Los dos valores deben ser mayores que cero.
            if debitos <= Decimal("0.00"):
                raise ValueError(
                    "El total de débitos debe ser mayor que cero."
                )

            if creditos <= Decimal("0.00"):
                raise ValueError(
                    "El total de créditos debe ser mayor que cero."
                )

            # 6. Aplicar la regla de partida doble.
            if debitos != creditos:
                raise ValueError(
                    "El total de débitos debe ser igual al total de créditos."
                )

            # 7. Solicitar al repositorio la creación.
            repositorio = SaldoInicialRepositorio()

            resultado = repositorio.crear_saldo_inicial_consecutivo(
                nit=nit,
                fecha_apertura=fecha_apertura,
                total_debitos=debitos,
                total_creditos=creditos
            )

            return {
                "ok": True,
                "mensaje": "Saldo inicial creado correctamente.",
                "datos": resultado
            }

        except ValueError as error:
            return {
                "ok": False,
                "error": str(error)
            }

        except Exception:
            return {
                "ok": False,
                "error": "No fue posible crear el saldo inicial."
            }
