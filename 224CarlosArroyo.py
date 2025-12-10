# Nombre del archivo: 224CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 28/10/2025
# Descripción general:  en este laboratorio deberá solicitar y capturar los
# siguientes datos del usuario (Nombre completo, edad, peso) e imprimirlos
# por pantalla dándole una bienvenida al sistema del usuario con un texto
# como Bienvenido (nombre) tu edad es (edad) y tu peso es (peso).

# Datos de entrada
nombre = input("Ingrese su nombre y primer apellido: ")
edad = int(input("Ingrese su edad: "))
peso = float(input("Ingrese su peso en kg: "))

# Dato de salida
bienvenida = f"Bienvenido {nombre}, tu edad es {edad} y tu peso es {peso:.2f}"

print(bienvenida)
