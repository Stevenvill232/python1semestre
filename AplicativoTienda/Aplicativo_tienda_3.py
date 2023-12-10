from Producto_3 import *
from Validaciones_num import *
from Tienda_3 import *
from Venta_3 import *
from Factura import *
import os


### Menu principal
def menu_principal():
    creado=False
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────MENU TIENDA (POO)────────────────┐")
                print("│ 1. Manejo de productos                      │")
                print("│ 2. Manejo de ventas                         │")
                print("│ 3. Manejo de pedidos                        │")
                print("│ 4. Estadisticas tienda                      │")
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
                            tienda=Menu_manejo_productos()
                            print("Tienda creada con exito")
                            creado=True
                        else:
                            print("Producto ya cargado")  
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        if creado==True:
                            Menu_manejo_ventas(tienda)
                        else:
                            print("No hay productos")
                        os.system('pause')   
                    case 3:
                        os.system('cls')
                        if creado==True:
                            Menu_manejo_pedidos(tienda)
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
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause') 


##### Manejo de productos
def Menu_manejo_productos():
    creado=False
    while True:
        try:
            while True:
                os.system('cls')
                print("┌─────────── MENU MANEJO DE PRODUCTOS ───────────────┐")
                print("│ 1. Cargar productos tienda  (obligatorio)          │")
                print("│ 2. Mostrar productos cargados                      │")
                print("│──────────────────by. *Franklin Villota* ───────────│")
                print("│                                                    │")
                print("│ 0. Salir                                           │")
                print("└────────────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))
                match opcion:
                    case 1:
                        os.system('cls') 
                        if creado==False:
                            tienda=Crear_Tienda()
                            creado=True
                        else:
                            print("Producto ya cargado")  
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        if creado==True:
                            tienda.mostrar_productos()
                        else:
                            print("No hay productos")
                        os.system('pause') 
                    case 0:
                        if creado==True:
                            print("Regresando al menu anterior")
                            return tienda
                            break
                        else:
                            print("No se cargaron productos (El programa fallara)")
                            return None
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


######  Manejo de ventas
def Menu_manejo_ventas(tienda):
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────   MENU MANEJO VENTAS   ────────────────┐")
                print("│ 1. Mostrar productos existentes                    │")
                print("│ 2. Realizar ventas                                 │")
                print("│ 3. Mostrar todas las facturas                      │")
                print("│ 4. Mostrar venta por producto                      │")
                print("│──────────────────by. *Franklin Villota* ───────────│")
                print("│                                                    │")
                print("│ 0. Salir                                           │")
                print("└────────────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))
                match opcion:
                    case 1:
                        os.system('cls') 
                        tienda.mostrar_productos()
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        vender_productos(tienda)
                        os.system('pause') 
                    case 3:
                        os.system('cls')
                        mostrar_facturas(tienda)
                        os.system('pause')
                    case 4:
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

def vender_productos(tienda):
    productos_vendidos = []

    while True:
        producto_nombre = input("Producto a vender: ")
        producto_seleccionado = tienda.buscar_producto(producto_nombre)

        if producto_seleccionado is not None:
            # Verificar si el producto ya está en alguna factura
            if any(factura.buscar_producto_facturado(producto_seleccionado.nombre) for factura in tienda.facturas):
                print("El producto ya se encuentra en la factura.")
                mostrar_producto_vendido(tienda, producto_seleccionado)
                
                option = input("Desea seguir adicionando productos (SI/NO): ")
                
                if option.upper() == 'NO':
                    break  # Salir del bucle si la opción es 'NO'
                elif option.upper() == 'SI':
                    continue  # Continuar con la siguiente iteración si la opción es 'SI'
                else:
                    print("Opción no válida. Saliendo del bucle.")
                    break  # Salir del bucle si la opción no es 'SI' ni 'NO'

            tienda.mostrar_atributos_producto(producto_seleccionado)
            cantidad = int(input(f'Digite la cantidad de {producto_seleccionado.nombre} que desea: '))
            
            if cantidad > 0 and cantidad <= producto_seleccionado.cantidad_bodega:
                valor_cobrar = tienda.vender_producto(producto_seleccionado, cantidad)
                productos_vendidos.append((producto_seleccionado, cantidad, valor_cobrar))
                print(f'PRODUCTO: {producto_seleccionado.nombre}, Cantidad: {cantidad}, Valor a cancelar: {valor_cobrar}')
                
                opcion = input("Desea adicionar mas cantidad: (SI/NO)")
                
                if opcion.upper() == 'SI':
                    continue
                else:
                    tienda.aumentar_factura(productos_vendidos)
                    break
            else:
                print("La cantidad ha superado la existencia de productos en bodega, lo sentimos")
        else:
            print("El producto no existe.")

def mostrar_facturas(tienda):
    for factura in tienda.facturas:
        print(f'         Factura N°{factura.numero_factura}')
        print("Productos vendidos ")
        factura.mostrar_lista_ventas()

    print("Valor total cancelado: ",tienda.dinero_en_caja) 

def venta_por_producto(tienda):
    while True:
        producto_nombre = input("Producto a consultar: ")
        producto_seleccionado = tienda.buscar_producto(producto_nombre)
        
        if producto_seleccionado is not None:
            # Verificar si el producto ya está en alguna factura
            if any(factura.buscar_producto_facturado(producto_seleccionado.nombre) for factura in tienda.facturas): #leerlo de izquierda a derecha (any retorna true o false)
                print("El producto sí ha sido vendido, detalles:")
                mostrar_producto_vendido(tienda, producto_seleccionado)
            else:
                print("El producto aún no ha tenido ventas")
            
            opcion = input("Desea consultar más productos: (SI/NO)")
            if opcion.upper() == 'SI':
                continue
            else:
                break
        else:
            print("El producto no existe")


#### Manejo de pedidos
def Menu_manejo_pedidos(tienda):
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────   MENU MANEJO PEDIDOS   ───────────────┐")
                print("│ 1. Realizar pedido                                 │")
                print("│ 2. Mostrar cantidades actualizadas de productos    │")
                print("│──────────────────by. *Franklin Villota* ───────────│")
                print("│                                                    │")
                print("│ 0. Salir                                           │")
                print("└────────────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))
                match opcion:
                    case 1:
                        os.system('cls') 
                        realizar_pedidos_tienda(tienda)
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        tienda.mostrar_cantidades_productos()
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
    
def realizar_pedidos_tienda(tienda):
    while True:
        producto_nombre = input("Producto a pedir: ")
        producto_seleccionado = tienda.buscar_producto(producto_nombre)
        if producto_seleccionado is not None:
            cantidad = int(input(f'Digite la cantidad de {producto_seleccionado.nombre} que desea: '))
            if cantidad >0 and cantidad>producto_seleccionado.cantidad_minima:
                objeto_venta=Venta(producto_seleccionado,cantidad,None)
                objeto_venta.realizar_pedido(producto_seleccionado,cantidad)
                print("Pedido exitoso**")
                print(f'PRODUCTO: {producto_seleccionado.nombre}, Cantidad pedida: {cantidad}')
                opcion = input("Desea realizar mas pedidos: (SI/NO)")
                if opcion.upper() == 'SI':
                    continue
                else:
                    break
            else:
                print(f"La cantidad a pedir debe ser mayor que la cantidad minima requerida por el producto({producto_seleccionado.cantidad_minima})")

    

#Funciones en general
def mostrar_producto_vendido(tienda, producto_seleccionado):
    print(f"Detalles del producto '{producto_seleccionado.nombre}':")

    for factura in tienda.facturas:
        for nombre_producto, cantidad, valor_cobrar in factura.ventas:
            if nombre_producto == producto_seleccionado.nombre:
                print(f'Cantidad Vendida: {cantidad}, Valor Cobrado: {valor_cobrar}')


menu_principal()