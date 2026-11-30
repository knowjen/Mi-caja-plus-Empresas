
from empresas.repositorios.empresa_repositorio import EmpresaRepositorio


class EmpresaServicio:

    def __init__(self):
        self.repositorio = EmpresaRepositorio()

    def _obtener_usuario(self, sesion_agw):
        """
        Obtiene la identidad del usuario desde la sesión
        que fue validada por el AGW.
        """

        id_usuario = sesion_agw.get("id_usuario")

        if not id_usuario:
            raise PermissionError("No se pudo identificar al usuario")

        return id_usuario
    
    

    def _verificar_permiso_creacion(self, sesion_agw):
        """
        Verifica que el usuario tenga el rol global CONTADOR.
        """
        rol = sesion_agw.get("rol")

        if rol != "CONTADOR":
            raise PermissionError(
                "No tienes permisos para crear empresas."
            )



    def _verificar_contador(self, sesion_agw):
        """
        Verifica si el usuario tiene el rol CONTADOR
        dentro de la empresa correspondiente.
        """

        rol = sesion_agw.get("rol_en_empresa")

        if rol != "CONTADOR":
            raise PermissionError(
                "No tienes permisos para realizar esta operación"
            )

    def listar_empresas(self, sesion_agw):
        """
        Lista las empresas asociadas al usuario autenticado.
        """

        id_usuario = self._obtener_usuario(sesion_agw)

        return self.repositorio.obtener_por_usuario(id_usuario)
    

    
    def crear_empresa(self, empresa, sesion_agw, datos_saldo=None):
        # 1. Verificar autorización global.
        self._verificar_permiso_creacion(sesion_agw)

        # 2. Obtener el usuario autenticado.
        id_usuario = self._obtener_usuario(sesion_agw)

        # 3. Obtener quién autorizó la operación.
        autorizado_por = sesion_agw.get("autorizado_por")

        if not autorizado_por:
            raise PermissionError(
                "No se pudo identificar quién autorizó la creación."
            )

        empresa.autorizado_por = autorizado_por

        # 4. Enviar la empresa y los datos del saldo
        # al repositorio para guardarlos en una sola transacción.
        return self.repositorio.crear_con_asociacion(
            empresa=empresa,
            id_usuario=id_usuario,
            datos_saldo=datos_saldo
        )



    def obtener_empresa(self, nit, sesion_agw):
        """
        Consulta una empresa comprobando que el usuario
        tenga una asociación activa con ella.
        """

        id_usuario = self._obtener_usuario(sesion_agw)

        empresa = self.repositorio.obtener_por_nit(
            nit,
            id_usuario
        )

        if empresa is None:
            raise LookupError(
                "Empresa no encontrada o sin acceso autorizado"
            )

        return empresa

    def actualizar_empresa(self, empresa, sesion_agw):
        """
        Actualiza los datos de una empresa.

        No modifica el estado, ya que esa operación
        corresponde exclusivamente a cambiar_estado_empresa().
        """

        id_usuario = self._obtener_usuario(sesion_agw)

        empresa_actual = self.repositorio.obtener_por_nit(
            empresa.nit,
            id_usuario
        )

        if empresa_actual is None:
            raise LookupError(
                "Empresa no encontrada o sin acceso autorizado"
            )

        self._verificar_contador(sesion_agw)

        # Conservamos el estado que ya tiene la empresa.
        if isinstance(empresa_actual, dict):
            empresa.estado = empresa_actual["estado"]
        else:
            empresa.estado = empresa_actual.estado

        return self.repositorio.actualizar(empresa)

    def cambiar_estado_empresa(self, nit, estado, sesion_agw):
        """
        Activa o inactiva una empresa.

        Solo permite esta operación al CONTADOR
        asociado a la empresa.
        """

        id_usuario = self._obtener_usuario(sesion_agw)

        empresa = self.repositorio.obtener_por_nit(
            nit,
            id_usuario
        )

        if empresa is None:
            raise LookupError(
                "Empresa no encontrada o sin acceso autorizado"
            )

        self._verificar_contador(sesion_agw)

        estados_permitidos = ["ACTIVO", "INACTIVO"]

        if estado not in estados_permitidos:
            raise ValueError("El estado indicado no es válido")

        return self.repositorio.cambiar_estado(nit, estado)
