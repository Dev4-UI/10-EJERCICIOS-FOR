# Ejercicio 1: Imprime los números del 1 al 100 y muestra su suma total

suma = 0

for i in range(1, 101):
    print(i, end=" ")
    suma += i

print()
print(f"\nSuma total: {suma}")
