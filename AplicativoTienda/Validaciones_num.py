class Validacion:
    @staticmethod
    def obtener_entero(mensaje):
        while True:
            try:
                valor = int(input(mensaje))
                return valor
            except ValueError:
                print("Por favor, ingrese un número entero válido.")

    @staticmethod
    def obtener_float(mensaje):
        while True:
            try:
                valor = float(input(mensaje))
                return valor
            except ValueError:
                print("Por favor, ingrese un número válido (puede incluir decimales).")
