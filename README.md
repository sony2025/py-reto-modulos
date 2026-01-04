# Reto Módulos - Sistema de Compras en Python

## Descripción
Este proyecto implementa un sistema de compras con dos clases principales:
- **Producto**: Maneja información de productos (nombre, precio, stock)
- **Compra**: Gestiona las transacciones de compra con validaciones

## Estructura del Proyecto
```
py-reto-modulos/
├── producto.py          # Clase Producto
├── reto-modulos.py      # Clase Compra y ejemplo de uso
├── test_validaciones.py # Pruebas de validación
└── README.md           # Este archivo
```

## Características
✅ **Gestión de Productos**: Crear productos con nombre, precio y stock  
✅ **Sistema de Compras**: Realizar compras con validación de stock  
✅ **Facturas Detalladas**: Generar facturas formateadas con fecha y totales  
✅ **Validaciones**: Control de stock, cantidades válidas y tipos de datos  
✅ **Actualización de Stock**: Reducción automática de inventario tras compras  

## Uso

### Ejecutar el programa principal:
```bash
python reto-modulos.py
```

### Ejecutar pruebas de validación:
```bash
python test_validaciones.py
```

## Ejemplo de Salida
```
=== PRODUCTOS DISPONIBLES ===
1. Producto: Laptop Gaming, Precio: $1500.00, Disponible: 10
2. Producto: Mouse Inalámbrico, Precio: $25.99, Disponible: 50
3. Producto: Teclado Mecánico, Precio: $89.99, Disponible: 15

=== REALIZANDO COMPRAS ===
✅ Compra 1 realizada exitosamente:
==================================================
          FACTURA DE COMPRA
==================================================
Fecha: 2026-01-04 01:48:57
Producto: Laptop Gaming
Cantidad: 2
Precio Unitario: $1500.00
--------------------------------------------------
TOTAL A PAGAR: $3000.00
==================================================
```

## Validaciones Implementadas
- ❌ Cantidad debe ser mayor a 0
- ❌ No se puede comprar más cantidad del stock disponible
- ❌ El producto debe ser una instancia válida de la clase Producto
- ✅ Reducción automática del stock tras compra exitosa

## Autor
Proyecto desarrollado como reto de programación modular en Python.