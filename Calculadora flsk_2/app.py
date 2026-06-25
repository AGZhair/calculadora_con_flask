from flask import Flask
from routes.calculadora_routes import calculadora_bp

app = Flask(__name__)

app.register_blueprint(calculadora_bp)

if __name__ == "__main__":
    app.run(debug=True)