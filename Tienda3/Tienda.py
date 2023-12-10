from Producto import *
from Factura import *
from Venta import *
class Tienda:
    dineroEnCaja=0
    numeroFactura=0
    def __init__(self, productos, facturas):
        self.productos = productos
        self.facturas = facturas
    

    def mostrarProductos(self):
        if len(self.productos) > 0:
            print('------Productos de la tienda--------')
            for producto in self.productos:
                print(producto)
        else:
            print('No hay productos en la tienda')
    

    def mostrarProducto(self, producto):
    # Eliminar espacios y convertir a minúsculas
        producto = producto.strip().lower()
        # Buscar el producto en la lista de productos
        if producto in self.productos:
            # Imprimir el producto
            print(producto)
        else:
            # Mostrar un mensaje de error con el nombre del producto
            print(f'No se encontró el producto {producto}')




    
    def adiccionarProductosTienda(self):
        self.productos.append(Producto('lapiz ',1,2000,50,10))
        self.productos.append(Producto('cuaderno ',1,3000,50,10))
        self.productos.append(Producto('aspirina ',2,1000,50,5))
        self.productos.append(Producto('arroz ',3,3000,50,5))
        self.productos.append(Producto('mantequilla ',3,3000,50,5))
        print('se ha creado una tienda con 5 productos ')
     
    def consultarProducto(self, producto):
        producto = producto.strip().lower() # Eliminar espacios y convertir a minúsculas
        for prod in self.productos:
            if prod.nombre.strip().lower() == producto: # Comparar con el nombre del producto en minúsculas
                return prod
        return None
    
    def mostrarFacturaDetalle(self):
        if len(self.facturas) > 0:
            print('--------Facturas Tienda-------')
            for factura in self.facturas:
                print('---------------------------')
                factura.mostrarFacturaDetalle()
        else:
            print('No se ha relizado ventas')

    def mostrarFacturasResumen(self):
        if len(self.facturas) > 0:
            print('---------Facturas Tienda--------')
            for factura in self.facturas:
                factura.mostrarFacturaResumen()
                print('------------------------------')
        else:
            print('No se han realizado ventas')

    def consultarFacturaNumero(self, numeroFactura):
        for factura in self.facturas:
            if factura.numeroFactura == numeroFactura:
                factura.mostrarFacturaDetalle()
                return factura
            print(factura)
        return None

    # Muestra el detalle de la venta en una tabla
    def consultarDetalleVentasProducto(self, producto):  
        ventaProducto = 0
        cantidadVendida = 0
        # Crea una tabla con los encabezados de las columnas
        print('| Número de factura | Producto | Cantidad | Valor |')
        print('|-------------------|----------|----------|-------|')
        for factura in  self.facturas:
            for venta in factura.ventas:
                # Compara los objetos Producto
                if venta.producto == producto:
                    # Agrega una fila con los datos de la venta
                    print(f'| {factura.numeroFactura} | {venta.producto.nombre} | {venta.cantidad} | {venta.producto.valorUnitario * venta.cantidad} |')
                    ventaProducto += venta.producto.valorUnitario * venta.cantidad
                    cantidadVendida += venta.cantidad
        # Muestra el total de la cantidad vendida y el valor de la venta
        print(f'Cantidad Vendida : {cantidadVendida} Valor venta : {ventaProducto}')
        return cantidadVendida, ventaProducto


    
    def totalVentaProductos(self):
        totalVentas = 0
        valorTotal = 0
        print('---------------------------')
        for prod in self.productos:
            if self.consultarProductoEnVentas(prod.nombre):
                cantidad,venta = self.consultarVentaProducto(prod.nombre)
                totalVentas += cantidad
                valorTotal += venta
                print(f'Producto: {prod.nombre} Cantidad vendida: {cantidad} Valor venta:{venta}')
        print('-----------------------------')
        print(f'Total Ventas: {totalVentas} Valor total: {valorTotal}')
    
    def consultarVentaProducto(self, producto):
        ventaProducto = 0
        cantidadVendida = 0
        for factura in self.facturas:
            for venta in factura.ventas:
                if venta.producto.nombre == producto:
                    ventaProducto += venta.producto.valorUnitario * venta.cantidad
                    cantidadVendida += venta.cantidad
        return cantidadVendida, ventaProducto

    def consultarProductoEnVentas(self, producto):
        for factura in self.facturas:
            for venta in factura.ventas:
                if venta.producto.nombre == producto:
                    return True
        return False

    def productoMasVendido(self):
        cmay=0
        pmay=None
        for prod in self.productos:
            if self.consultarProductoEnVentas(prod.nombre):
                cantidad, venta = self.consultarVentaProducto(prod.nombre)
                if cantidad > cmay:
                    cmay = cantidad
                    pmay = prod
        if pmay is not None:
            print(f'El producto más vendido es {pmay.nombre} con {cmay} unidades')
        else:
            print('No se han vendido productos')

    
    def promedioVentas(self):
        cProductos=0
        sumaVentas=0
        for prod in self.productos:
            cantidad, venta = self.consultarVentaProducto(prod.nombre)
            cProductos += cantidad
            sumaVentas += venta
        if cProductos > 0:
            promedio= Tienda.dineroEnCaja / cProductos
            print(f'Total valor ventas: {Tienda.dineroEnCaja}')
            print(f'Total cantidad de productos vendios: {cProductos}')
            print(f'Promedio ventas: {promedio}')
        else:
            print('No hay ventas')

    def promedioVentasProducto(self):
        self.mostrarProductos()
        while True:
            producto = input('Digitar Producto: ')
            productosel = self.consultarProducto(producto)
            if productosel != None:
                cantidad, venta = self.consultarVentaProducto(producto)
                if cantidad > 0:
                    promedio = venta / cantidad
                    print(f'Producto: {productosel.nombre}')
                    print(f'Cantidad vendida: {cantidad}')
                    print(f'Valor total de ventas: {venta}')
                    print(f'Promedio de venta por unidad: {promedio}')
                break
            else:
                print(f'Producto {producto} no existe')

    
    """def realizarVenta2(self):
        numeroFactura= Tienda.numeroFactura+1
        factura = Factura(numeroFactura)
        while True:
            self.mostrarProductos()
            producto = input('Digitar producto:')
            productoal = self.consultarProducto(producto)
            if productoal != None:
                ventaFactura,indice = factura.buscarProductoFactura(producto)
                if ventaFactura != None:
                    #actualiza cantidad de producto que ya esta en la factura
                    print(f'El producto {producto} ya esta en la factura')
                    print(ventaFactura)
                    r=input('¿Quiere adicionar mas cantidad? (si/no): ').strip().lower()
                    if r=='si':
                        print(ventaFactura.producto)
                        while True:
                            cantidadVenta = int(input ('Dijitar cantidad :'))
                            if cantidadVenta>0 and cantidadVenta <= ventaFactura.producto.cantidadBodega:
                                cantidadv = ventaFactura.cantidad+cantidadVenta
                                ventaFactura.producto.cantidadBodega += ventaFactura.cantidad
                                factura.valorFactura -= ventaFactura.cantidad * ventaFactura.producto.valorUnitario # Usar valorUnitario en lugar de cantidadBodega
                                Tienda.dineroEnCaja -= ventaFactura.cantidad * ventaFactura.producto.valorUnitario # Usar valorUnitario en lugar de cantidadBodega
                                factura.eliminarProductoFactura(indice)
                                break
                            else:
                                print('Cantidad invalida')
                        else:
                            continue
                else:
                    print(productoal)
                    cantidad = int(input('Dijitar cantidad: '))
                    if productoal.cantidadBodega > cantidad:
                        cantidadv = cantidad
                    elif productoal.cantidadBodega > 0:
                        cantidadv = productoal.cantidadBodega
                    else:
                        print('No hay productos a la venta')
                        continue
                valorVenta = productoal.valorUnitario* cantidadv
                print('--------------Detalles Venta---------------')
                print(f'Cantidad: {cantidadv} \n Valor unitario: {productoal.valorUnitario}')
                Tienda.dineroEnCaja = Tienda.dineroEnCaja + valorVenta
                venta = Venta(productoal,cantidadv)
                factura.ventas.insert(indice, venta) # Usar insert en lugar de append
                factura.valorFactura += valorVenta
                productoal.cantidadBodega -= cantidadv
            resp=input('¿Quiere adicionar o eliminar algun producto? (si/no/eliminar): ').strip().lower()
            if resp == 'no':
                self.facturas.append(factura)
                factura.mostrarFacturaDetalle()
                Tienda.numeroFactura += 1
                break
            elif resp == 'eliminar':
                # Mostrar la factura con detalle
                factura.mostrarFacturaDetalle()
                # Pedir al usuario el nombre del producto a eliminar
                nombre = input('Digite el nombre del producto a eliminar: ').strip().lower() # Eliminar espacios y convertir a minúsculas
                # Buscar el producto y el índice en la factura
                producto, indice = factura.buscarProductoFactura(nombre)
                # Validar que el producto exista en la factura
                if producto != None:
                    # Eliminar el producto de la factura
                    factura.eliminarProductoFactura(indice)
                    # Actualizar el dinero en caja de la tienda
                    Tienda.dineroEnCaja -= valorVenta
                else:
                    # Mostrar un mensaje de error
                    print(f'No se encontró el producto {nombre} en la factura')
            else:
                print(f'Producto {producto} no existe')"""

            
    def realizarVenta3(self):
        #mostrar productos
        numeroFactura=Tienda.numeroFactura+1
        #crear objeto factura
        factura=Factura(numeroFactura)
        #realizar ciclo para llenar productos
        while True:
            b1=0
            #mostrar productos
            self.mostrarProductos()
            #obtener producto  
            producto=input('Digitar producto -> ')
            #validar producto
            productoal=self.consultarProducto(producto)
            if productoal!=None:
                ventafactura,indice=factura.buscarProductoFactura(producto)
                if ventafactura!=None:
                    #actualizar cantidad de producto que ya está en la factura
                    print(f'producto {producto} ya está en la factura \n')
                    print(ventafactura)
                    
                    respv=input('Adicionar más cantidad si/no').strip().lower()
                    if respv=='si':
                        print(ventafactura.producto)
                        while True:
                            cantidadventa=int(input('digitar cantidad: '))
                            if cantidadventa>0 and cantidadventa<=ventafactura.producto.cantidadBodega:
                                #ventafactura.cantidad+=cantidadventa
                                cantidadv=ventafactura.cantidad+cantidadventa
                                ventafactura.producto.cantidadBodega+=ventafactura.cantidad
                                factura.valorFactura-=ventafactura.cantidad*ventafactura.producto.valorUnitario
                                Tienda.dineroEnCaja-=ventafactura.cantidad*ventafactura.producto.valorUnitario
                                factura.eliminarProductoFactura(indice)
                                break
                            else:
                                print('cantidad invalida')
                    else:
                        b1=1
                else:    
                    #mostrar información producto
                    print(productoal)
                    #self.mostrarProducto(producto)
                    #determinar cantidad
                    cantidad=int(input('digitar cantidad :'))
                    #validar cantidad
                    if productoal.cantidadBodega>cantidad:
                        cantidadv=cantidad
                    elif productoal.cantidadBodega>0:
                        cantidadv=productoal.cantidadBodega
                    else:
                        print('No hay productos a la venta ')
                        continue 
                    #con información válida se genera la venta
                if b1==0:
                    valorVenta=productoal.valorUnitario*cantidadv
                    print('Detalles venta \n ----------------------')
                    print(f'Cantidad {cantidadv} \nValor unitario {productoal.valorUnitario} \nTotal venta = {valorVenta}')
                    #actualiza dinero en caja de la tienda
                    Tienda.dineroEnCaja=Tienda.dineroEnCaja + valorVenta
                    #genera objeto venta para llenar en factura
                    venta=Venta(productoal,cantidadv)
                    #adiciona venta a factura
                    factura.ventas.append(venta)
                    #lleva el valor de la factura
                    factura.valorFactura+=valorVenta
                    #disminuye la cantidad de productos vendidos
                    productoal.cantidadBodega-=cantidadv
            resp=input('Adicionar más productos? (s/n) ->')
            if (resp=='N' or resp=='n'):
                #si no hay más productos se adiciona la factura a las facturas
                self.facturas.append(factura)
                #muestra el el detalle de la factura
                factura.mostrarFacturaDetalle()
                #actualiza el número de factura
                Tienda.numeroFactura+=1
                break
            else:
                print(f'producto {producto} no existe')
                
    '''def realizarVenta(self):
        numeroFactura= Tienda.numeroFactura + 1
        #crear objeto factura
        factura = Factura(numeroFactura)
        #realizar ciclo para llenar productos
        seguir = True
        while seguir:
            self.mostrarProductos()
            producto = input('Dijitar producto : ').strip().lower() # Eliminar espacios y convertir a minúsculas
            productoal = self.consultarProducto(producto)
            if productoal != None:
                #mostrar informacion del producto
                print(productoal)
                cantidad =int(input('Digitar cantidad : ').strip()) # Eliminar espacios
                #validad cantidad
                if productoal.cantidadBodega > cantidad:
                    cantidadv = cantidad
                elif productoal.cantidadBodega > 0:
                    cantidadv = productoal.cantidadBodega
                else:
                    print ('No hay productos a la venta')
                    continue
                
                valorVenta = productoal.valorUnitario * cantidadv
                print('-----Detalles Venta-------')
                print(f'Cantidad: {cantidadv} \nValor unitario: {productoal.valorUnitario}')
                #actualizar dinero en caja
                Tienda.dineroEnCaja = Tienda.dineroEnCaja + valorVenta
                venta = Venta(productoal,cantidad)
                #adicciona venta a la factura
                factura.ventas.append(venta)
                #lleva el valor de la factura
                factura.valorFactura += valorVenta
                productoal.cantidadBodega -= cantidadv
                resp= input('¿Quiere adiccionar mas productos o eliminar algun producto? (Si /No / Eliminar): ').strip().lower() # Eliminar espacios y convertir a minúsculas
                if resp =='no':
                    self.facturas.append(factura)
                    factura.mostrarFacturaDetalle()
                    Tienda.numeroFactura += 1
                    seguir = False
                    # Agregar una opción para eliminar un producto de la factura
                elif resp == 'eliminar':
                    # Mostrar la factura con detalle
                    factura.mostrarFacturaDetalle()
                    # Pedir al usuario el nombre del producto a eliminar
                    nombre = input('Digite el nombre del producto a eliminar: ').strip().lower() # Eliminar espacios y convertir a minúsculas
                    # Buscar el producto y el índice en la factura
                    producto, indice = factura.BuscarProductoFactura(nombre)
                    # Validar que el producto exista en la factura
                    if producto != None:
                        # Eliminar el producto de la factura
                        factura.eliminarProductoFactura(indice)
                        # Actualizar el dinero en caja de la tienda
                        Tienda.dineroEnCaja -= valorVenta
                    else:
                        # Mostrar un mensaje de error
                        print(f'No se encontró el producto {nombre} en la factura')
            else:
                print(f'Producto {producto} no existe')''' 

                             


        