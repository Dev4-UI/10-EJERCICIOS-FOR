# Ejercicio 7: Calcula el promedio de N números ingresados por el usuario

n = int(input("¿Cuántos números deseas ingresar? "))

suma = 0
for i in range(1, n + 1):
    num = float(input(f"Ingresa el número {i}: "))
    suma += num

promedio = suma / n
print(f"\nSuma: {suma}")
print(f"Promedio de {n} números: {promedio:.2f}")
