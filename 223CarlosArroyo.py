# Nombre del archivo: 223CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 28/10/2025
# Descripción general:  para este laboratorio deberá generar
# operaciones de suma, resta, división y multiplicación entre
# un par de números que soporten decimales y que se capturen de la entrada
# del usuario.

# Variables de entrada
numero1 = float(input("Ingrese el primero valor númerico: "))
numero2 = float(input("Ingrese el segundo valor númerico: "))

#operaciones aritmeticas
suma = round(numero1 + numero2, 2)
resta = round(numero1 - numero2, 2)
multiplicacion = round(numero1 * numero2, 2)

if numero2 != 0:
    division = round(numero1 / numero2, 2)
else:
    division = "Error. el segundo valor deber ser diferente a cero."

print(f"La suma de {numero1} y {numero2} es igual a {suma}")
print(f"La resta de {numero1} y {numero2} es igual a {resta}")
print(f"La multiplicacion de {numero1} y {numero2} es igual a {multiplicacion}")
print(f"La division de {numero1} y {numero2} es igual a {division}")
