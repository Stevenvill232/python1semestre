import os
from Tienda import *
from Producto import *
from Factura import *
from Venta import *

def crearTienda():
    tienda = Tienda([],[])
    tienda.adiccionarProductosTienda()
    return tienda

def menuPrincipal():
    os.system('cls')
    creada = False
    while True:    
        print('------Menu Principal------')
        print(' 1. Crear Tienda')
        print(' 2. Mostar Productos')
        print(' 3. Manejo ventas')
        print(' 4. Manejo estadisticas')
        print(' 5. Salir')
        print('---------------------------')    
        try:        
            opcion = int(input('Digite una opcion: '))       
            match opcion:
                case 1: 
                    if not  creada:
                        tienda = crearTienda()
                        creada = True
                        os.system('pause')
                        
                    else:
                        print(' Ya existen productos en la tienda ')
                        os.system('pause')
                case 2:
                    if creada:
                        tienda.mostrarProductos()
                        os.system('pause')
                      
                    else:
                        print('No hay productos en la tienda')
                        os.system('pause')
                        os.system('cls')
                case 3:
                    if creada:
                        os.system('cls')
                        menuVentas(tienda)
                    else:
                        print('No hay productos en la tienda ')
                        os.system('pause') 
                                   
                case 4:
                    if  creada:
                        os.system('cls')
                        menuEstadisticas(tienda)
                    else:
                        print('No hay productos en la tienda')
                        os.system('pause')                                       
                case 5:
                    break 
                case other:
                    print('Ha dijitado una opcion invalida')
                    os.system('pause')
        except ValueError:
            os.system('cls')
            print('ERROR: Digite un valor entero')
            os.system('pause')
            os.system('cls')           
            
def menuVentas(tienda):
    while True:      
        os.system('cls')
        print('-----------Menu Ventas------------')
        print(' 1. Realizar venta')
        print(' 2. Mostrar Facturas Resumen')
        print(' 3. Ventas por producto')
        print(' 4. Mostrar Facturas con Detalle')
        print(' 5. Buscar Factura')
        print(' 6. Salir')
        print('----------------------------------')      
        try:      
            opcion = int(input('Digite una opcion: ')) 
            match opcion:
                case 1: 
                    tienda.realizarVenta3()
                    os.system('pause')
                case 2:
                    tienda.mostrarFacturasResumen()
                    os.system('pause')
                case 3:
                    producto = input('Digite el producto a buscar: ')
                    tienda.consultarDetalleVentasProducto(producto)
                    os.system('pause')
                case 4:
                    tienda.mostrarFacturaDetalle()
                    os.system('pause')    
               
                case 5:
                    numero= int(input('Ingrese el numero de la factura a consultar: '))
                    tienda.consultarFacturaNumero(numero)
                    os.system('pause')  

                case 6:
                    print('Regresar al menu principal')
                    os.system('pause')
                    break
                case other:
                    print('Ha dijitado una opcion invalida')
                    os.system('pause')
                    os.system('cls')
        except ValueError:
            os.system('cls')
            print('ERROR: Digite un valor entero')
            os.system('pause')
            os.system('cls') 
    

def menuEstadisticas(tienda):
    while True:    
        os.system('cls')
        print('-----------Menu Estadisticas-----------')
        print(' 1. Ventas Totales')
        print(' 2. Ventas por producto')
        print(' 3. Promedio ventas')
        print(' 4. Producto más vendido')
        print(' 5. Promedio ventas por producto')
        print(' 6. Salir')
        print('---------------------------------------')            
        
        try:
            opc = int(input('Digite una opcion: '))
            match opc:
                case 1: 
                    tienda.totalVentaProductos()
                    os.system('pause')
                case 2:
                    prod=input('Dijite el producto a buscar: ')
                    tienda.consultarDetalleVentasProducto(prod)
                    os.system('pause')
                case 3:
                    tienda.promedioVentas()
                    os.system('pause')
                case 4:
                    tienda.productoMasVendido()
                    os.system('pause')
                case 5:
                    tienda.promedioVentasProducto()
                    os.system('pause')

                case 6:
                    print('Regresar al menu principal')
                    os.system('pause')
                    os.system('cls')
                    break
                case other:
                    print('ha dijitado una opcion invalida')
                    os.system('pause')
                    os.system('cls')
        except ValueError:
            os.system('cls')
            print('\nERROR: Digite un valor entero\n')
            os.system('pause')
            os.system('cls') 
def main():
    menuPrincipal()
if __name__ == '__main__':
    main()   