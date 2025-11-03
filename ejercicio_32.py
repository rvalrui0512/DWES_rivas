#Ejercicio 32: Lista de últimos elementos: Usa slicing para crear una lista que contenga los tres últimos elementos de una lista de números del 1 al 10.
numeros = list(range(1, 11))
ultimos_tres = numeros[-3:]
print(ultimos_tres)