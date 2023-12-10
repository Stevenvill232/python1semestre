from Recursos import *
from Usuario import *

class Prestamos:
    def __init__(self,usuarios,recursos):
        self.usuarios=usuarios
        self.recursos=recursos
    
    def crear_usuario(self):
        cod_usuario = input("Codigo de usuario: ")
        if cod_usuario not in self.usuarios:
            print("Lo adiccionaremos al sistema, brinde los siguientes datos: ")
            nom = input("Nombre de usuario: ")
            tipo = input("Tipo de usuario: ")
            self.usuarios.append(Usuario(nom, tipo, cod_usuario))
        else:
            print("Ya se encuentra registrado")
    
    def crear_recursos(self, codigo, nombre):
        recurso = Recursos(codigo, nombre)
        self.recursos.append(recurso)
        print(f"Recurso {recurso.nombre} agregado.")


    def mostrar_recursos(self):
        if len(self.recursos)>0:
            print("Recursos a prestar: ")
            for elemento in self.recursos:
                print(f'Nombre del recurso: {elemento.nombre}, Codigo del recurso: {elemento.codigo}')
        else:
            print("No hay recursos por mostrar")
    
    def mostrar_usuarios(self):
        if len(self.usuarios)>0:
            print("Recursos a prestar: ")
            for elemento in self.usuarios:
                print(f'Nombre del usuario: {elemento.nombre}, Codigo del usuario: {elemento.codigo}, Tipo de usuario: {elemento.tipo}')
        else:
            print("No hay usuarios")

    def realizar_prestamo(self, usuarios, recursos):
        if not usuarios or not recursos:
            print("No hay usuarios o recursos registrados para realizar préstamos.")
            return

        cod_usuario = input("Ingrese el código del usuario que realizará el préstamo: ")

        usuario_existente = next((usuario for usuario in usuarios.usuarios if usuario.codigo == cod_usuario), None)

        if usuario_existente is None:
            print("El usuario no está registrado.")
            return

        cod_recurso = input("Ingrese el código del recurso que se prestará: ")

        recurso_disponible = next((recurso for recurso in recursos.recursos if recurso.codigo == cod_recurso), None)

        if recurso_disponible is None:
            print("El recurso no está disponible.")
            return

        # Verificamos si el usuario ya tiene el recurso prestado
        if (cod_usuario, cod_recurso) in self.prestamos_activos:
            print("El usuario ya tiene este recurso prestado.")
            return

        # Realizamos el préstamo
        self.prestamos_activos.append((cod_usuario, cod_recurso))
        print(f"Préstamo realizado. Usuario: {cod_usuario}, Recurso: {cod_recurso}")

    def realizar_devolucion(self, usuarios, recursos):
        if not usuarios or not recursos:
            print("No hay usuarios o recursos registrados para realizar devoluciones.")
            return

        cod_usuario = input("Ingrese el código del usuario que realizará la devolución: ")

        usuario_existente = next((usuario for usuario in usuarios.usuarios if usuario.codigo == cod_usuario), None)

        if usuario_existente is None:
            print("El usuario no está registrado.")
            return

        cod_recurso = input("Ingrese el código del recurso que se devolverá: ")

        recurso_prestado = (cod_usuario, cod_recurso)

        if recurso_prestado not in self.prestamos_activos:
            print("El usuario no tiene este recurso prestado.")
            return

        # Realizamos la devolución
        self.prestamos_activos.remove(recurso_prestado)
        print(f"Devolución realizada. Usuario: {cod_usuario}, Recurso: {cod_recurso}")


