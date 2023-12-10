class Leer:
    def __init__(self):
        pass
    def leerInt(cadena):
        while True:
            try:
                dato= int(input(cadena))
                return dato
            except ValueError:
                print('Error de sintaxis : Digitar valor Entero')

    def leerFloat(cadena):
        while True:
            try:
                dato= float(input(cadena))
                return dato
            except ValueError:
                print('Error de sintaxis : Digitar valor Real')
