"""
Prueba de validaciones del sistema de compras
"""

from producto import Producto
from datetime import datetime

class Compra:
    def __init__(self, producto, cantidad):
        if not isinstance(producto, Producto):
            raise ValueError("El producto debe ser una instancia de la clase Producto")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        if cantidad > producto.cantidad_disponible:
            raise ValueError(f"No hay suficiente stock. Disponible: {producto.cantidad_disponible}")
        
        self.producto = producto
        self.cantidad = cantidad
        self.fecha = datetime.now()
        
        # Reducir el stock del producto
        producto.reducir_stock(cantidad)

    def total_compra(self):
        return self.producto.precio * self.cantidad

    def mostrar_factura(self):
        factura = f"{'='*50}\n"
        factura += f"          FACTURA DE COMPRA\n"
        factura += f"{'='*50}\n"
        factura += f"Fecha: {self.fecha.strftime('%Y-%m-%d %H:%M:%S')}\n"
        factura += f"Producto: {self.producto.nombre}\n"
        factura += f"Cantidad: {self.cantidad}\n"
        factura += f"Precio Unitario: ${self.producto.precio:.2f}\n"
        factura += f"{'-'*50}\n"
        factura += f"TOTAL A PAGAR: ${self.total_compra():.2f}\n"
        factura += f"{'='*50}\n"
        return factura

def probar_validaciones():
    print("=== PRUEBA DE VALIDACIONES ===\n")
    
    # Crear un producto con poco stock
    producto_limitado = Producto("Producto Limitado", 100.00, 3)
    print(f"Producto creado: {producto_limitado}\n")
    
    # Intentar comprar más cantidad de la disponible
    try:
        print("Intentando comprar 5 unidades (stock disponible: 3)...")
        compra_invalida = Compra(producto_limitado, 5)
    except ValueError as e:
        print(f"✅ Validación exitosa: {e}\n")
    
    # Intentar comprar cantidad negativa
    try:
        print("Intentando comprar -2 unidades...")
        compra_invalida = Compra(producto_limitado, -2)
    except ValueError as e:
        print(f"✅ Validación exitosa: {e}\n")
    
    # Compra válida
    try:
        print("Realizando compra válida de 2 unidades...")
        compra_valida = Compra(producto_limitado, 2)
        print(f"✅ Compra exitosa!")
        print(compra_valida.mostrar_factura())
        print(f"Stock actualizado: {producto_limitado}")
    except ValueError as e:
        print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    probar_validaciones()