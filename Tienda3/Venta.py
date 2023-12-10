class Venta:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad

    def __str__(self):
        return(f'Producto: {self.producto.nombre} Cantidad: {self.cantidad} valor: {self.producto.valorUnitario}')
    
    #def mostarVenta(self):
        #print(f'Producto:{self.producto.nombre} Cantida:{self.cantidad} Valor: {self.producto.valorUnitario}')