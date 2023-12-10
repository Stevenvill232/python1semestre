from Prestamos import *
from Recursos import *
from Usuario import *
import os

def menu_principal():
    creado = False
    recursos = None
    usuarios = None

    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────MENU TIENDA (POO)────────────────┐")
                print("│ 1. Manejo de recursos                       │")
                print("│ 2. Manejo de usuarios                       │")
                print("│ 3. Manejo de prestamos y devoluciones       │")
                print("│─────────────────────────────────────────────│")
                print("│                                             │")
                print("│ 0. Salir                                    │")
                print("└─────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion = int(input('Elija una opción: '))

                match opcion:
                    case 1:
                        os.system('cls') 
                        if not creado:
                            recursos = Manejo_recursos()
                            print("Recursos creados con éxito")
                            creado = True
                        else:
                            print("Recursos ya cargados")  
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        if creado:
                            usuarios = Manejo_usuarios(recursos)
                        else:
                            print("No hay productos")
                        os.system('pause')   
                    case 3:
                        os.system('cls')
                        if creado:
                            Menu_manejo_prestamos_devoluciones(recursos,usuarios)
                        else:
                            print("No hay productos")
                        os.system('pause')  
                    case 0:
                        print("Fin de menu")
                        break
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opción, inténtalo de nuevo")
            os.system('pause') 

############b MANEJO RECURSOS
def Manejo_recursos():
    creado = False
    while True:
        try:
            while True:
                os.system('cls')
                print("┌──────────   MENU MANEJO DE RECURSOS   ─────────────┐")
                print("│ 1. Adicionar recursos                             │")
                print("│ 2. Consultar recurso                               │")
                print("│──────────────────by. *Franklin Villota* ───────────│")
                print("│                                                    │")
                print("│ 0. Salir                                           │")
                print("└────────────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion = int(input('Elija una opción: '))

                match opcion:
                    case 1:
                        os.system('cls') 
                        if not creado:
                            recursos = Adicionar_recurso()
                            print("Recursos creados con éxito")
                            creado = True
                        else:
                            print("Recursos ya cargados")  
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        if creado:
                            recursos.mostrar_recursos()
                        else:
                            print("No hay productos")
                        os.system('pause')
                    case 0:
                        if creado:
                            print("Regresando al menú anterior")
                            return recursos
                        else:
                            print("No se cargaron productos (El programa fallará)")
                            return None
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opción, inténtalo de nuevo")
            os.system('pause') 

def Adicionar_recurso():
    recursos = Prestamos([], [])
    while True:
        print("Ingrese los siguientes datos de recursos: ")
        codigo = int(input("Digite el código del recurso: "))
        nombre = input("Digite el nombre del recurso: ")
        recursos.crear_recursos(codigo, nombre)
        resp_2 = input("¿Desea cargar más recursos? (SI/NO): (Recuerde que si digita (NO) ya no se podrán volver a agregar más recursos al salir de esta opción) ──>")
        if resp_2.upper() == 'NO':
            break
    return recursos

########### MANEJO USUARIOS

def Adicionar_usuario(recursos):
    usuarios = Prestamos([], recursos)
    while True:
        print("Ingrese los siguientes datos de usuario: ")
        usuarios.crear_usuario()
        resp_2 = input("¿Desea cargar más usuarios? (SI/NO)──>")
        if resp_2.upper() == 'NO':
            break
    
    return usuarios

def Manejo_usuarios(recursos):
    creado = False
    while True:
        try:
            while True:
                os.system('cls')
                print("┌──────────   MENU MANEJO DE RECURSOS   ─────────────┐")
                print("│ 1. Adicionar usuarios                             │")
                print("│ 2. Consultar usuarios                              │")
                print("│──────────────────by. *Franklin Villota* ───────────│")
                print("│                                                    │")
                print("│ 0. Salir                                           │")
                print("└────────────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion = int(input('Elija una opción: '))

                match opcion:
                    case 1:
                        os.system('cls') 
                        if not creado:
                            usuarios = Adicionar_usuario(recursos)
                            print("Usuarios cargados con éxito")
                            creado = True
                        else:
                            print("Usuarios ya cargados")  
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        if creado:
                            usuarios.mostrar_usuarios()
                        else:
                            print("No hay productos")
                        os.system('pause')
                    case 0:
                        if creado:
                            print("Regresando al menú anterior")
                            return usuarios
                        else:
                            print("No se cargaron productos (El programa fallará)")
                            return None
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opción, inténtalo de nuevo")
            os.system('pause') 

############ Manejo de prestamos y devoluciones
def Menu_manejo_prestamos_devoluciones(recursos,usuarios):
    prestamos = Prestamos(usuarios, recursos)
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────   MENU PRESTAMOS Y DEVOLUCIONES   ───────────────┐")
                print("│ 1. Prestamo de recurso                             │")
                print("│ 2. Devolucion de recursos                          │")
                print("│ 3. Mostrar prestamo usuario                        │")
                print("│ 4. Mostrar prestamos usuarios                      │")
                print("│──────────────────by. *Franklin Villota* ───────────│")
                print("│                                                    │")
                print("│ 0. Salir                                           │")
                print("└────────────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion = int(input('Elija una opción: '))

                match opcion:
                    case 1:
                        os.system('cls') 
                        recursos.realizar_prestamo(recursos,usuarios)
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        recursos.realizar_devolucion(usuarios, recursos)
                        os.system('pause') 
                    case 3:
                        os.system('cls')
                        os.system('pause')
                    case 4:
                        os.system('cls')
                        os.system('pause')
                    case 0:
                        print("Regresando al menú anterior")
                        break
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opción, inténtalo de nuevo")
            os.system('pause') 

menu_principal()
