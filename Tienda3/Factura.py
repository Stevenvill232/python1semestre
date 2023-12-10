class Factura:
    def __init__(self, numero):
        self.numeroFactura = numero
        self.valorFactura = 0
        self.ventas = []
    
    def mostrarFacturaDetalle(self):
        print(f'Factura.No.{self.numeroFactura}')
        print('----------------------------------------------')
        for venta in self.ventas:
            print(venta)
        print('-----------------------------------------------')
        print(f'Valor Total Factura : ${self.valorFactura}')

    
    def mostrarFacturaResumen(self):
        print(f'Factura.No.{self.numeroFactura}\tValor Total Factura: {self.valorFactura}')

    def buscarProductoFactura(self, producto):
        indice = 0
        for venta in self.ventas:
            # Usar casefold() en ambas cadenas para comparar sin distinción de mayúsculas y minúsculas
            if venta.producto.nombre.casefold() == producto.casefold():
                # Si son iguales, devolver la venta y el índice de la lista
                return venta, indice
            indice += 1
        # Si no se encuentra el producto, devolver None y 0
        return None, 0




    # Definir el método eliminarProductoFactura que recibe el índice del producto como parámetro
    def eliminarProductoFactura(self, indice):
        prod=self.ventas.pop(indice)
        print('el elemento ha sido eliminado')
        print(prod)
    


