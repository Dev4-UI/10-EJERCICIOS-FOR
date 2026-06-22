# Ejercicio 6: Invierte un número entero usando iteración

numero = int(input("Ingresa un número entero: "))

numero_str = str(abs(numero))
invertido = ""
for digito in numero_str:
    invertido = digito + invertido

resultado = int(invertido)
if numero < 0:
    resultado = -resultado

print(f"\nNúmero original: {numero}")
print(f"Número invertido: {resultado}")
