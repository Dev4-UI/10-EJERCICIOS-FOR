# Ejercicio 2: Tabla de multiplicar de un número ingresado por el usuario (1–12)

numero = int(input("Ingresa un número para ver su tabla de multiplicar: "))

print(f"\nTabla de multiplicar del {numero}:")
for i in range(1, 13):
    print(f"{numero} x {i} = {numero * i}")
