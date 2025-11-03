# Suma de números pares: Escribe un programa en Python que use un bucle for para calcular la suma de todos los números pares del 1 al 100.
suma_pares = 0
for numero in range(1, 101):
    if numero % 2 == 0:
        suma_pares += numero
print("la suma de todos los numeros pares del 1 al 100 es:", suma_pares)