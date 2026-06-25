from flask import Blueprint, render_template, request, redirect, url_for
from calculator.core import CalculadoraCore

calculadora_bp = Blueprint("calculadora", __name__)

calc = CalculadoraCore()


@calculadora_bp.route("/", methods=["GET"])
def index():
    return render_template("index.html", display=calc.obtener_expresion())


@calculadora_bp.route("/input", methods=["POST"])
def input_value():
    valor = request.form.get("valor")
    calc.agregar(valor)
    return redirect(url_for("calculadora.index"))


@calculadora_bp.route("/clear", methods=["POST"])
def clear():
    calc.limpiar()
    return redirect(url_for("calculadora.index"))


@calculadora_bp.route("/delete", methods=["POST"])
def delete():
    calc.borrar()
    return redirect(url_for("calculadora.index"))


@calculadora_bp.route("/calculate", methods=["POST"])
def calculate():
    calc.calcular()
    return redirect(url_for("calculadora.index"))