
class ExcepcionDominio(Exception):
    """
    Excepción para errores relacionados con las reglas
    de negocio y validaciones del dominio.
    """

    def __init__(self, mensaje: str):
        super().__init__(mensaje)
        self.mensaje = mensaje
