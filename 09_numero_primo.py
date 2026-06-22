# Ejercicio 9: Determina si un número es primo

numero = int(input("Ingresa un número para verificar si es primo: "))

es_primo = True

if numero < 2:
    es_primo = False
else:
    for i in range(2, int(numero ** 0.5) + 1):
        if numero % i == 0:
            es_primo = False
            break

if es_primo:
    print(f"\n{numero} ES un número primo")
else:
    print(f"\n{numero} NO es un número primo")
