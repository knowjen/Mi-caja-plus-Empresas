from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from servicios import (
    autenticar_usuario_login,
    solicitar_recuperacion_clave,
    confirmar_nueva_clave,
    autorizar_peticion_agw,
    registrar_nuevo_usuario,
    vincular_usuario_empresa,
    modificar_estado_usuario,
    modificar_estado_vinculo_empresa
)

MAX_BYTES_PETICION = 8192  


class ManejadorAGWUsuarios(BaseHTTPRequestHandler):

    def _enviar_cabeceras_cors(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")

    def _responder_json(self, resultado: dict) -> None:
        copia_respuesta = dict(resultado)
        codigo_http = int(copia_respuesta.pop("codigo", 200))
        payload = json.dumps(copia_respuesta, default=str).encode("utf-8")

        self.send_response(codigo_http)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self._enviar_cabeceras_cors()
        self.end_headers()
        self.wfile.write(payload)

    def _leer_cuerpo_json(self) -> dict | None:
        try:
            largo = int(self.headers.get("Content-Length", 0))
            if largo <= 0 or largo > MAX_BYTES_PETICION:
                return None
            crudo = self.rfile.read(largo).decode("utf-8")
            datos = json.loads(crudo)
            return datos if isinstance(datos, dict) else None
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            return None

    def _extraer_token_header(self) -> str:
        cabecera = self.headers.get("Authorization", "")
        if not isinstance(cabecera, str):
            return ""
        return cabecera.removeprefix("Bearer ").strip()

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self._enviar_cabeceras_cors()
        self.end_headers()

    def do_POST(self) -> None:
        cuerpo = self._leer_cuerpo_json()
        if cuerpo is None:
            self._responder_json({
                "ok": False,
                "codigo": 400,
                "error": "Cuerpo JSON invalido, vacio o excede 8 KB."
            })
            return

        ruta = self.path.rstrip("/")

#ENDPOINTS

        #LOGIN
        if ruta == "/agw/login":
            credencial = str(cuerpo.get("credencial", ""))
            contrasena = str(cuerpo.get("contrasena", ""))
            resultado = autenticar_usuario_login(credencial, contrasena)
            self._responder_json(resultado)

        #RECUPERACION CUENTA
        elif ruta == "/agw/recuperar":
            correo = str(cuerpo.get("correo_electronico", ""))
            identificacion = str(cuerpo.get("identificacion", ""))
            resultado = solicitar_recuperacion_clave(correo, identificacion)
            self._responder_json(resultado)

        #CLAVE NUEVA
        elif ruta == "/agw/nueva-clave":
            token_rec = str(cuerpo.get("token_recuperacion", ""))
            nueva_clave = str(cuerpo.get("nueva_contrasena", ""))
            resultado = confirmar_nueva_clave(token_rec, nueva_clave)
            self._responder_json(resultado)

        #VERIFICACION DE ACCESO
        elif ruta == "/agw/verificar-acceso":
            token = self._extraer_token_header()
            modulo = str(cuerpo.get("modulo", ""))
            nit = str(cuerpo.get("nit", ""))
            resultado = autorizar_peticion_agw(token, modulo, nit)
            self._responder_json(resultado)

        #ENDPOINTS SOLO DEL CONTADOR
        elif ruta == "/usuarios/crear":
            token = self._extraer_token_header()
            resultado = registrar_nuevo_usuario(token, datos=cuerpo)
            self._responder_json(resultado)

        elif ruta == "/usuarios/vincular-empresa":
            token = self._extraer_token_header()
            resultado = vincular_usuario_empresa(token, datos=cuerpo)
            self._responder_json(resultado)

        elif ruta == "/usuarios/estado":
            token = self._extraer_token_header()
            resultado = modificar_estado_usuario(token, datos=cuerpo)
            self._responder_json(resultado)

        elif ruta == "/usuarios/estado-vinculo":
            token = self._extraer_token_header()
            resultado = modificar_estado_vinculo_empresa(token, datos=cuerpo)
            self._responder_json(resultado)

        else:
            self._responder_json({
                "ok": False,
                "codigo": 404,
                "error": f"El endpoint '{self.path}' no existe en el AGW de Usuarios."
            })


if __name__ == "__main__":
    host = "127.0.0.1"
    puerto = 8000
    servidor = ThreadingHTTPServer((host, puerto), ManejadorAGWUsuarios)
    print(f"Servidor AGW de Usuarios activo en http://{host}:{puerto}")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        print("\nApagando el Servidor AGW de forma segura...")
        servidor.server_close()