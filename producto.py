"""
Clase Producto con atributos de nombre, precio y cantidad disponible.
"""

class Producto:
    def __init__(self, nombre, precio, cantidad_disponible):
        self.nombre = nombre
        self.precio = precio
        self.cantidad_disponible = cantidad_disponible
    
    def __str__(self):
        return f"Producto: {self.nombre}, Precio: ${self.precio:.2f}, Disponible: {self.cantidad_disponible}"
    
    def reducir_stock(self, cantidad):
        """Reduce el stock disponible después de una compra"""
        if cantidad <= self.cantidad_disponible:
            self.cantidad_disponible -= cantidad
            return True
        else:
            return False
    
    def agregar_stock(self, cantidad):
        """Agrega stock al producto"""
        self.cantidad_disponible += cantidad