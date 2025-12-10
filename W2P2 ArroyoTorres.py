# Nombre del archivo:232CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 29/10/2025
# Descripción general: Programa 2. Escribir un programa que solicite al usuario un articulo
# realice los calculor prederminados.

# Datos de entrada
precioCompra = float(input("Ingrese el precio de compra del articulo ($): "))
precioVenta = float(input("Ingrese el precio de venta del articulo ($): "))

# Formulas para los calculos, procesamiento del programa 2
aumentoPrecio = precioVenta - precioCompra
porcentajeAumento = (aumentoPrecio / precioCompra) * 100
margenBeneficio = (aumentoPrecio / precioVenta) * 100

print(f"El aunmento del precio es igual a ${aumentoPrecio:.2f}")
print(f"El porcentaje de aumento es igual a {porcentajeAumento:.1f}%")
print(f"El margen de beneficio es igual a {margenBeneficio:.1f}%")
