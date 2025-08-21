# src/routes.py

# g: objeto global de la solicitud para acceder a la conexión de la base de datos
from flask import Blueprint, jsonify, request, g
from .services import cv_service  # Importamos el servicio que usará el endpoint del CV

# 1. Crear el Blueprint
# 'api' es el nombre del blueprint.
# url_prefix añade '/api/v1' al inicio de todas las rutas definidas aquí.
bp = Blueprint('api', __name__, url_prefix='/api/v1')


# 2. Aquí está tu endpoint de prueba '/getTable'
# La nueva URL completa será: http://127.0.0.1:5000/api/v1/get-tables
@bp.route('/get-tables', methods=['GET'])
def get_tables():
    """
    Endpoint para obtener la lista de tablas de la base de datos.
    """
    # Verificamos si la conexión a la base de datos se estableció correctamente
    if not hasattr(g, 'cursor') or g.cursor is None:
        return jsonify({"error": "No se pudo establecer la conexión con la base de datos"}), 500

    try:
        # Usamos el cursor que se creó y adjuntó al objeto 'g' en __init__.py
        cursor = g.cursor
        
        cursor.execute("SHOW TABLES")
        tables_raw = cursor.fetchall()
        
        tables_list = [table[0] for table in tables_raw]
        
        return jsonify({"tables": tables_list}), 200
    except Exception as e:
        # Capturamos cualquier otro error durante la ejecución de la consulta
        return jsonify({"error": str(e)}), 500


# 3. Este es el nuevo endpoint que crearás para procesar los CVs
@bp.route('/parse-cv', methods=['POST'])
def parse_cv_route():
    """
    Endpoint para recibir un archivo PDF (CV) y devolver la información estructurada.
    """
    if 'file' not in request.files:
        return jsonify({"error": "No se encontró el archivo en la solicitud"}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({"error": "No se seleccionó ningún archivo"}), 400

    # Aquí llamarías a tu lógica de servicio (aún por implementar)
    # Por ahora, devolvemos una respuesta de ejemplo
    # structured_data = cv_service.process_cv(file)
    
    return jsonify({
        "message": "Archivo recibido correctamente",
        "filename": file.filename,
        "data": "El procesamiento del CV aún no está implementado." # Placeholder
    }), 200