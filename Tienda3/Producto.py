class Producto:
    def __init__(self, nombre, tipo, valorUnitario,cantidadBodega,cantidadMinima):
        self.nombre = nombre
        self.tipo = tipo
        self.valorUnitario = valorUnitario
        self.cantidadBodega = cantidadBodega
        self.cantidadMinima = cantidadMinima

    def __str__(self):
        return 'Nombre: {}, Valor: {}, Tipo: {}, Cantidad en Bodega: {}'.format(self.nombre, self.valorUnitario, self.tipo, self.cantidadBodega)


    