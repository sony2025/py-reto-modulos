"""
Define una clase llamada Compra 
con los atributos de producto, cantidad y fecha actual de la compra, 
además crea un método para mostrar el total de la compra 
y un método para mostrar la factura. 
Crea la clase Producto en un archivo diferente 
con los atributos de nombre, precio y cantidad disponible. 
Importa la clase Compra e instancia un producto y
utilízalo para instanciar una compra y 
generar una factura.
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
    

# Ejemplo de uso
if __name__ == "__main__":
    try:
        # Crear productos
        producto1 = Producto("Laptop Gaming", 1500.00, 10)
        producto2 = Producto("Mouse Inalámbrico", 25.99, 50)
        producto3 = Producto("Teclado Mecánico", 89.99, 15)
        
        print("=== PRODUCTOS DISPONIBLES ===")
        print(f"1. {producto1}")
        print(f"2. {producto2}")
        print(f"3. {producto3}")
        print()
        
        # Realizar compras
        print("=== REALIZANDO COMPRAS ===")
        
        # Compra 1
        compra1 = Compra(producto1, 2)
        print("✅ Compra 1 realizada exitosamente:")
        print(compra1.mostrar_factura())
        
        # Compra 2
        compra2 = Compra(producto2, 5)
        print("✅ Compra 2 realizada exitosamente:")
        print(compra2.mostrar_factura())
        
        # Mostrar stock actualizado
        print("=== STOCK ACTUALIZADO ===")
        print(f"1. {producto1}")
        print(f"2. {producto2}")
        print(f"3. {producto3}")
        
    except ValueError as e:
        print(f"❌ Error en la compra: {e}")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
    
    
    
