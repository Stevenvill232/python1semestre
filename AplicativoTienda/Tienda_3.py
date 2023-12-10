from Producto_3 import *
from Venta_3 import *
from Factura import *

class Tienda:
    dinero_en_caja = 0
    numero_facturas = 1

    def __init__(self, productos=None, facturas=None):
        self.productos = productos if productos is not None else []
        self.facturas = facturas if facturas is not None else []

    def adicionar_Productos_Tienda(self, nombre, tipo, valor_u, cantid_bodega, cantid_minima, cantidad_vendida):
        self.productos.append(Producto(nombre, tipo, valor_u, cantid_bodega, cantid_minima, cantidad_vendida))

    def mostrar_productos(self):
        if len(self.productos) > 0:
            print("Productos en la tienda:")
            for producto in self.productos:
                print(producto)
        else:
            print("No hay productos en la tienda.")

    def buscar_producto(self, nombre_producto):
        for producto in self.productos:
            if producto.nombre == nombre_producto:
                return producto
        return None  

    def mostrar_atributos_producto(self, producto):
        if producto:
            print(f"Atributos del producto {producto.nombre}:")
            print(f"Nombre: {producto.nombre}")
            print(f"Tipo: {producto.tipo}")
            print(f"Valor Unitario: {producto.valor_unitario}")
            print(f"Cantidad en Bodega: {producto.cantidad_bodega}")
            print(f"Cantidad vendida: {producto.cantidad_vendida}")
        else:
            print(f"No se encontró el producto.")

    def vender_producto(self, producto, cantidad):
        objeto_venta = Venta(producto, cantidad, producto.valor_unitario)
        valor_cobrar = objeto_venta.realizar_venta(producto, cantidad, producto.valor_unitario)

        self.dinero_en_caja += valor_cobrar
        return valor_cobrar

    def aumentar_factura(self, productos_vendidos):
        # Crear una nueva factura y agregarla a la lista de facturas
        factura_actual = Factura(self.numero_facturas)
        
        for producto, cantidad, valor_cobrar in productos_vendidos:
            factura_actual.producto_ventas(producto, cantidad, valor_cobrar)
        
        self.facturas.append(factura_actual)
        self.numero_facturas += 1

    def mostrar_cantidades_productos(self):
        if len(self.productos) > 0:
            for producto in self.productos:
                print(f"Nombre: {producto.nombre}")
                print(f"Tipo: {producto.tipo}")
                print(f"Cantidad en Bodega: {producto.cantidad_bodega}")
                print(f"Cantidad vendida: {producto.cantidad_vendida}")
        else:
            print("No hay productos en la tienda.")
        



