import os
import mysql.connector
from dotenv import load_dotenv

# Cargar las variables del archivo .env
load_dotenv()

def obtener_conexion():
    try:
        conexion = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            port=int(os.getenv("DB_PORT", 3306)),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD", ""),
            charset="utf8mb4"
        )

        return conexion

    except mysql.connector.Error as error:
        print(f"Error al conectar con MySQL: {error}")
        return None