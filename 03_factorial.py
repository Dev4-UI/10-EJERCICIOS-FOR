# Ejercicio 3: Calcula el factorial de un número ingresado

numero = int(input("Ingresa un número para calcular su factorial: "))

factorial = 1
for i in range(1, numero + 1):
    factorial *= i

print(f"\n{numero}! = {factorial}")
