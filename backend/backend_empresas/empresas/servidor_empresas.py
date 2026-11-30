from flask import Flask, jsonify

from empresas.rutas.empresa_rutas import empresa_bp


def crear_aplicacion():
    app = Flask(__name__)

    # Registrar las rutas de Empresas
    app.register_blueprint(empresa_bp)

    @app.route("/", methods=["GET"])
    def inicio():
        return jsonify({
            "ok": True,
            "mensaje": "Microservicio de Empresas funcionando"
        })

    @app.route("/api/empresas/estado", methods=["GET"])
    def estado():
        return jsonify({
            "ok": True,
            "servicio": "Empresas",
            "estado": "Activo"
        })

    return app


if __name__ == "__main__":
    aplicacion = crear_aplicacion()

    aplicacion.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
