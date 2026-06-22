# Ejercicio 10: Recorre un texto e imprime solo las vocales

texto = input("Ingresa un texto: ")

vocales = "aeiouAEIOU"
print("\nVocales encontradas:")
for letra in texto:
    if letra in vocales:
        print(letra, end=" ")

print()
