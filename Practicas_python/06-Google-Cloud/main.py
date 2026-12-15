import os
from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return "Hola desde mi primer servicio en Google Cloud"

if __name__ == "__main__":
    puerto = int(os.environ.get('PORT', 8080))
    app.run(host="0.0.0.0", port=puerto)