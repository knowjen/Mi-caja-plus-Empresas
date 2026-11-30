import os
from mysql.connector import pooling
from dotenv import load_dotenv

load_dotenv()

_pool_conexiones = None

_VARIABLES_REQUERIDAS = ("DB_HOST", "DB_PORT", "DB_USER", "DB_PASSWORD", "DB_NAME")


def obtener_conexion():
    global _pool_conexiones
    if _pool_conexiones is None:
        faltantes = [var for var in _VARIABLES_REQUERIDAS if os.getenv(var) is None]
        if faltantes:
            raise RuntimeError(
                f"Error critico: Faltan variables de BD en el archivo .env: {', '.join(faltantes)}"
            )

        # 2. Conecta usando exclusivamente lo que diga el .env
        _pool_conexiones = pooling.MySQLConnectionPool(
            pool_name="mcp2_pool_usuarios",
            pool_size=5,
            pool_reset_session=True,
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT")),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            charset="utf8mb4",
            collation="utf8mb4_general_ci"
        )
    return _pool_conexiones.get_connection()