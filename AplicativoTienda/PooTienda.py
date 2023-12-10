import os
from Producto import *
from Tienda import *

def crear_tienda():
    p_1=Producto('LAPIZ',1,2000,50,5,0)
    p_2=Producto('CUADERNO',1,3000,50,5,0)
    p_3=Producto('ASPIRINA',2,1000,50,3,0)
    p_4=Producto('ARROZ',3,5000,50,2,0)
    tienda=Tienda(p_1,p_2,p_3,p_4)
    return tienda

    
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
                print("│ 5. Estadisticas                             │")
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
                            tienda=crear_tienda()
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
                            Menu_Ventas(tienda)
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


#### REALIZAR VENTAS
def realizar_venta(tienda):
    while True:
        producto = input("Producto a vender: ")
        producto_seleccionado = tienda.consultar_producto(producto.upper())
        
        if producto_seleccionado is not None:
            tienda.mostrar_1_producto(producto.upper())
            cantidad = int(input(f'Digite la cantidad de {producto_seleccionado.nombre} que desea: '))

            if cantidad > 0:
                valor = tienda.valor_unitario(producto.upper())
                venta = tienda.realizar_venta(producto_seleccionado, cantidad, valor)

                if venta > 0:
                    tienda.dinero_en_caja += venta
                    tienda.ventas_realizadas+=1
                    tienda.lista_ventas.append(producto_seleccionado.nombre)
                    print("Venta realizada. Su valor a cancelar es:", venta, " El costo por unidad incluido el iva fue de:", valor)
                else:
                    print("No se realizo la venta")
                break
            else:
                print("La cantidad debe ser mayor que cero")
                break
        else:
            print("El producto no existe. Por favor, vuelva a ingresarlo.")

def mostrar_ventas(tienda):
    if tienda.ventas_realizadas>0:
        print("Ventas realizadas hasta el momento: ",tienda.ventas_realizadas)
        lista_productos=tienda.lista_ventas
        print("Los productos vendidos son:")
        Tienda.mostrar_lista_ventas(lista_productos)
    else:
        print("Aun no se han realizado ventas")

def venta_por_producto(tienda):
    producto=input("Producto a consultar si se ha vendio: ")
    producto_seleccionado = tienda.consultar_producto(producto.upper())
    if producto_seleccionado is not None:
        print("El producto si se ha vendido, una cantidad de: ",producto_seleccionado.cantidad_vendida,"veces")
    else:
        print("El producto digitado no se ha vendido")

def Menu_Ventas(tienda):
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────MENU VENTAS (POO)────────────────┐")
                print("│ 1. Realizar venta                           │")
                print("│ 2. Mostrar ventas realizadas                │")
                print("│ 3. Consultar venta por producto             │")
                print("│──────────────────by. *Franklin Villota* ────│")
                print("│                                             │")
                print("│ 0. Salir                                    │")
                print("└─────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))
                match opcion:
                    case 1:
                        os.system('cls')
                        realizar_venta(tienda)
                        os.system('pause')
                    case 2 :
                        os.system('cls')
                        mostrar_ventas(tienda)
                        os.system('pause')
                    case 3:
                        os.system('cls')
                        venta_por_producto(tienda)
                        os.system('pause')
                    case 0:
                        print("Regresando al menu anterior")
                        break
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause') 

#### REALIZAR PEDIDOS
def producto_saldo_minimo(tienda):
    print("Productos con saldo minimo: ")
    tienda.mostrar_productos()
    #hacer un vambio con la cantidad minima 


def realizar_pedido(tienda):
    while True:
        producto = input("Producto a pedir: ")
        producto_seleccionado = tienda.consultar_producto(producto.upper())

        if producto_seleccionado is not None:
            print('''El producto es valido: 
            ''')
            tienda.mostrar_1_producto(producto.upper())
            cantidad=int(input("Cantidad que desea pedir del anterior producto: "))

            if cantidad>0:
                producto_seleccionado.cantidad_bodega+=cantidad
                print("El pedido a sido exitoso, ahora la cantidad en bodega es de: ",producto_seleccionado.cantidad_bodega)
                print("El producto actualizado es: ")
                tienda.mostrar_1_producto(producto.upper())
                break
            else:
                print("La cantidad debe ser mayor a cero")
        else:
            print("El producto no existe. Por favor, vuelva a ingresarlo")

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

def Menu_Estadisticas():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌─────────MENU ESTADISTICAS (POO)─────────────┐")
                print("│ 1. Ventas totales                           │")
                print("│ 2. Venta por producto                       │")
                print("│ 3. Promedio ventas                          │")
                print("│ 4. Producto mas vendido                     │")
                print("│──────────────────by. *Franklin Villota* ────│")
                print("│                                             │")
                print("│ 0. Salir                                    │")
                print("└─────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))
                match opcion:
                    case 1:
                        os.system('pause')
                    case 2 :
                        os.system('pause')
                    case 3:
                        os.system('pause')
                    case 4: 
                        os.system('pause')
                    case 5:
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

menu_principal()