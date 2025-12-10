# Nombre del archivo: 225CarlosArroyo
# Nombre del autor: Carlos Arroyo Torres
# Fecha: 28/10/2025
# Descripción general: Cálculo de valores
# de porcentajes con números enteros y debe permitir decimales, adicionalmente
# el resultado debe estar ajustado a dos decimales (redondear la respuesta).

# Datos de entrada
numero = float(input("Ingrese un valor númerico: "))
porcentaje = float(input("Ingresa el porcentaje que deseas realizar: "))

# Operación aritmetica
resultado = round(numero * (porcentaje / 100), 2)

# Dato de entrada final
resultadoFinal = f"El {porcentaje}% de {numero} es igual a {resultado}"

print(resultadoFinal)
