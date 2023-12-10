class Tienda:
    dinero_en_caja=0 #clase (atributos)
    ventas_realizadas=0
    lista_ventas=[]
    def __init__(self,pr1,pr2,pr3,pr4):
        self.producto_1=pr1
        self.producto_2=pr2
        self.producto_3=pr3
        self.producto_4=pr4

    def mostrar_productos(self): ###de instancia
        print(f'''                      
Producto 1: 
        {self.producto_1}
Producto 2:
        {self.producto_2}
Producto 3:
                  {self.producto_3}
Producto 4: 
                  {self.producto_4}''')
    
    def mostrar_lista_ventas(lista_procesar):
        for elemnto in lista_procesar:
            print(elemnto)



    def consultar_producto(self,producto):
        if self.producto_1.nombre == producto:
            return self.producto_1
        elif self.producto_2.nombre == producto:
            return self.producto_2
        elif producto==self.producto_3.nombre:
            return self.producto_3
        elif producto==self.producto_4.nombre:
            return self.producto_4

    def mostrar_1_producto(self,producto):
        if self.producto_1.nombre == producto:
            print(self.producto_1)
        elif self.producto_2.nombre == producto:
            print(self.producto_2)
        elif producto==self.producto_3.nombre:
            print(self.producto_3)
        elif producto==self.producto_4.nombre:
            print(self.producto_4)      
    
    def valor_unitario(self,producto):
        if producto==self.producto_1.nombre:
            valor=self.producto_1.valor_unitario*0.16
            valor_cobrar=valor+self.producto_4.valor_unitario
            return valor_cobrar
        elif producto==self.producto_2.nombre:
            valor=self.producto_2.valor_unitario*0.16
            valor_cobrar=valor+self.producto_2.valor_unitario
            return valor_cobrar
        elif producto==self.producto_3.nombre:
            valor=self.producto_3.valor_unitario*0.12
            valor_cobrar=valor+self.producto_3.valor_unitario
            return valor_cobrar
        elif producto==self.producto_4.nombre:
            valor=self.producto_4.valor_unitario*0.04
            valor_cobrar=valor+self.producto_4.valor_unitario
            return valor_cobrar

    def realizar_venta(self,producto,cantidad,valor):
        if producto.cantidad_bodega>=cantidad:
            producto.cantidad_bodega-=cantidad
            producto.cantidad_vendida+=cantidad
            venta=valor*cantidad
            return venta
        else:
            print("No hay suficioende producto en la tienda")
            return 0

    #determinar cual producto son los que tienen minimo
    #consultar un producto
    #A la hora de vender el producto se debera sumarle el iva, 16 % paleria, super mercado 4%, drogueria 12% 


        

        
