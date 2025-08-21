# src/__init__.py

from flask import Flask, g
import mysql.connector
from mysql.connector import Error

def create_app():
    app = Flask(__name__)

    # Configuración de la base de datos
    app.config['DB_CONFIG'] = {
        "host": "127.0.0.1",
        "user": "root",
        "password": "",
        "database": "OptiHire",
        "port": 3306
    }

    # ---- GESTIÓN DE LA CONEXIÓN DB ----
    
    # Esta función se ejecutará ANTES de cada solicitud para abrir una conexión
    @app.before_request
    def get_db():
        if 'db' not in g:
            try:
                g.db = mysql.connector.connect(**app.config['DB_CONFIG'])
                g.cursor = g.db.cursor()
            except Error as e:
                # Manejar el error si la conexión falla
                print(f"Error al conectar a la base de datos: {e}")
                g.db = None
                g.cursor = None

    # Esta función se ejecutará DESPUÉS de cada solicitud para cerrar la conexión
    @app.teardown_request
    def teardown_db(exception):
        db = g.pop('db', None)
        cursor = g.pop('cursor', None)
        if cursor:
            cursor.close()
        if db is not None and db.is_connected():
            db.close()
            print("Conexión a MySQL cerrada.")

    # ---- REGISTRO DE RUTAS ----
    
    # Registrar los endpoints desde routes.py
    from . import routes
    app.register_blueprint(routes.bp)
    
    return app