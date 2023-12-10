class Factura:
    def __init__(self, numero):
        self.numero_factura = numero
        self.valor_factura = 0
        self.ventas = []

    def producto_ventas(self, producto, cantidad, valor_cobrar):
        self.ventas.append((producto.nombre, cantidad, valor_cobrar))

    def mostrar_lista_ventas(self):
        for producto in self.ventas:
            nombre_producto, cantidad_vendida, valor_cobrado = producto
            print(f'Nombre: {nombre_producto}, Cantidad Vendida: {cantidad_vendida}, Valor Cobrado: {valor_cobrado}')

    def buscar_producto_facturado(self, nombre_producto):
        for producto in self.ventas:
            if producto[0] == nombre_producto:
                return True
        return False
