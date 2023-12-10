class Venta:
    def __init__(self,producto,cantidad,valor):
        self.producto=producto
        self.cantidad=cantidad
        self.valor=valor

    def __str__(self):
        return (f'Nombre {self.producto}')    
    
    def vender_producto(self):
        valor=self.cantidad * self.valor
        return valor

    def realizar_venta(self,producto,cantidad,valor):
        if producto.cantidad_bodega>=cantidad:
            producto.cantidad_bodega-=cantidad
            producto.cantidad_vendida+=cantidad
            venta=valor*cantidad
            return venta
        else:
            print("No hay suficioende producto en la tienda")
            return 0
    
    def realizar_pedido(self,producto,cantidad):
        if cantidad>=producto.cantidad_minima:
            producto.cantidad_bodega+=cantidad
        else:
            print(f"La cantidad a pedir debe ser mayor que la cantidad minima sugerida({producto.cantidad_minima})")
            return 0   
    
    
