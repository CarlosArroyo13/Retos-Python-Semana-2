# Nombre del archivo: 222CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 28/10/2025
# Descripción general:  para este laboratorio deberá generar
# operaciones de suma, resta, división y multiplicación entre
# un par de números que se capturen de la entrada del usuario.

# Variables de entrada
numero1 = int(input("Ingrese el primero valor númerico: "))
numero2 = int(input("Ingrese el segundo valor númerico: "))

#operaciones aritmeticas
suma = numero1 + numero2
resta = numero1 - numero2
multiplicacion = numero1 * numero2

if numero2 != 0:
    division = numero1 / numero2
else:
    division = "Error. el segundo valor deber ser diferente a cero."

print(f"La suma de {numero1} y {numero2} es igual a {suma}")
print(f"La resta de {numero1} y {numero2} es igual a {resta}")
print(f"La multiplicacion de {numero1} y {numero2} es igual a {multiplicacion}")
print(f"La division de {numero1} y {numero2} es igual a {division}")
