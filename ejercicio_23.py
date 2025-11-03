#Ejercicio 23: Lista de números: Crea una lista de números del 1 al 10 y usa un bucle para imprimir solo los números pares.
numeros = list(range(1, 11))
for numero in numeros:
    if numero % 2 == 0:
        print(numero)