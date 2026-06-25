import math

class CalculadoraCore:
    def __init__(self):
        self.expresion = ""

    def agregar(self, valor: str):
        self.expresion += str(valor)

    def limpiar(self):
        self.expresion = ""

    def borrar(self):
        self.expresion = self.expresion[:-1]

    def obtener_expresion(self):
        return self.expresion

    def calcular(self):
        try:
            resultado = eval(
                self.expresion,
                {
                    "__builtins__": None,
                    "sin": lambda x: math.sin(math.radians(x)),
                    "cos": lambda x: math.cos(math.radians(x)),
                    "tan": lambda x: math.tan(math.radians(x)),
                    "sqrt": math.sqrt,
                    "log": math.log10,
                    "ln": math.log,
                    "pi": math.pi,
                    "e": math.e,
                    "pow": pow,
                }
            )

            self.expresion = str(resultado)
            return self.expresion

        except Exception:
            self.expresion = ""
            return "Error"