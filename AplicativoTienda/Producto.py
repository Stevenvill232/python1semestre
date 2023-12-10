class Producto:
    def __init__(self,nombre,tipo,valor_unitario,cantidad_bodega,cantidad_minima,cantidad_vendida):
        self.nombre=nombre
        self.tipo=tipo
        self.valor_unitario=valor_unitario
        self.cantidad_bodega=cantidad_bodega
        self.cantidad_minima=cantidad_minima
        self.cantidad_vendida=cantidad_vendida
    
    def __str__(self):
        return (f'''
        Nombre: {self.nombre}
        Tipo: {self.tipo}
        Valor unitario: {self.valor_unitario}
        Cantidad de productos: {self.cantidad_bodega}''')


