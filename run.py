# run.py

from src import create_app

# Llama a la 'Application Factory' para crear una instancia de la aplicación
app = create_app()

if __name__ == '__main__':
    # Ejecuta la aplicación con el servidor de desarrollo de Flask
    app.run(debug=True)