# Ejercicio 5: Cuenta cuántos múltiplos de 3 hay entre 1 y N

n = int(input("Ingresa el valor de N: "))

contador = 0
for i in range(1, n + 1):
    if i % 3 == 0:
        contador += 1

print(f"\nHay {contador} múltiplos de 3 entre 1 y {n}")
