# Nombre del archivo:231CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 29/10/2025
# Descripción general: Programa 1. Escribir un programa que solicite al usuario un articulo
# realice los calculor prederminados.

# Variables de entrada inicializadas en cero
precioArticulo = 0.0
pesoLibra = 0
pesoOnza = 0
totalOnzas = 0
precioOnza = 0.0

# Datos solicitados al usuario
precioArticulo = float(input("Ingresa el precio del articulo ($): "))
pesoLibra = int(input("Ingresa el peso del articulo en libras(numero entero): "))
pesoOnza = int(input("Ingresa el peso del articulo en onzas(numero entero): "))

# Calculos de procesamiento del problema 1
totalOnzas = pesoOnza + (pesoLibra * 16)
precioOnza = precioArticulo / totalOnzas

# Salida del resultado final
print(f"Precio por onza: ${precioOnza:.2f}")
