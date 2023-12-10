from Producto_3 import *
from Validaciones_num import *
from Tienda_3 import *
from Venta_3 import *
from Factura import *
import os

def menu_principal():
    creado=False
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────MENU TIENDA (POO)────────────────┐")
                print("│ 1. Cargar productos tienda                  │")
                print("│ 2. Mostrar productos cargados               │")
                print("│ 3. Vender producto                          │")
                print("│ 4. Realizar pedido                          │")
                print("│ 5. Menu estadisticas                        │")
                print("│──────────────────by. *Franklin Villota* ────│")
                print("│                                             │")
                print("│ 0. Salir                                    │")
                print("└─────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))
                match opcion:
                    case 1:
                        os.system('cls') 
                        if creado==False:
                            tienda=Crear_Tienda()
                            print("Tienda creada")
                            creado=True
                        else:
                            print("Producto ya cargado")  
                        os.system('pause')      
                    case 2 :
                        os.system('cls')
                        if creado==True:
                            tienda.mostrar_productos()
                        else:
                            print("No hay productos")
                        os.system('pause')     
                    case 3:
                        os.system('cls')
                        if creado==True:
                            vender_producto(tienda)
                            os.system('pause')
                        else:
                            print("No hay productos")
                    case 4:
                        os.system('cls')
                        if creado==True:
                            Menu_Pedido(tienda)
                            os.system('pause')
                        else:
                            print("No hay productos")
                    case 5:
                        os.system('cls')
                        if creado==True:
                            Menu_estadisticas(tienda)
                            os.system('pause')
                        else:
                            print("No hay productos")
                    case 0:
                        print("Fin de menu")
                        break
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause') 

def Crear_Tienda():
    tienda = Tienda([], [])
    validador = Validacion()

    while True:
        print("Ingrese los siguientes datos: ")
        nombre = input("Nombre del producto: ")
        tipo = validador.obtener_entero("Tipo de producto: ")
        val_uni = validador.obtener_float("Valor unitario: ")
        canti_bodeg = validador.obtener_entero("Cantidad en bodega: ")
        cant_min = validador.obtener_entero("Cantidad mínima: ")
        
        tienda.adicionar_Productos_Tienda(nombre, tipo, val_uni, canti_bodeg, cant_min,0)
        
        resp_2 = input("¿Desea cargar más productos? (SI/NO): (Recuerde que si digita (NO) ya no se podrán volver a agregar más productos al salir de esta opción) ──>")
        if resp_2.upper() == 'NO':
            break
    
    return tienda

def Menu_Pedido(tienda):
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────MENU PEDIDO (POO)────────────────┐")
                print("│ 1. Productos con saldo minimo               │")
                print("│ 2. Realizar pedido                          │")
                print("│──────────────────by. *Franklin Villota* ────│")
                print("│                                             │")
                print("│ 0. Salir                                    │")
                print("└─────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))
                match opcion:
                    case 1:
                        os.system('cls')
                        producto_saldo_minimo(tienda)
                        os.system('pause')
                    case 2 :
                        os.system('cls')
                        realizar_pedido(tienda)
                        os.system('pause')
                    case 0:
                        print("Fin de menu")
                        break
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause') 


def Menu_estadisticas(tienda):
    return ola


def vender_producto(tienda):
    while True:
        tienda.mostrar_productos()
        producto_nombre = input("Producto a vender: ")
        producto_seleccionado = tienda.buscar_producto(producto_nombre)
        
        if producto_seleccionado is not None:
            tienda.mostrar_atributos_producto(producto_seleccionado)
            cantidad = int(input((f'Digite la cantidad de {producto_seleccionado.nombre} que desea: ')))
            
            if cantidad > 0 and cantidad <= producto_seleccionado.cantidad_bodega:
                objeto_venta = Venta(producto_seleccionado.nombre, cantidad, producto_seleccionado.valor_unitario)
                valor_cobrar = objeto_venta.realizar_venta(producto_seleccionado, cantidad, producto_seleccionado.valor_unitario)
                
                tienda.numero_facturas += 1
                factura_actual = Factura(tienda.numero_facturas)
                
                print(f"            Factura N°:{tienda.numero_facturas}")
                print(objeto_venta)
                print("Cantidad vendida: ", cantidad)
                print("Total a pagar:", valor_cobrar)
                
                tienda.dinero_en_caja += valor_cobrar
                tienda.facturas.append(factura_actual)  # Asumiendo que hay una lista de facturas en tu clase Tienda
                break
            elif cantidad <= 0:
                print("La cantidad debe ser mayor que cero.")
            else:
                print("No hay suficientes productos en bodega.")
        else:
            print("El producto no existe.")




                

        

menu_principal()