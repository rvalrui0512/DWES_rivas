#Ejercicio 28: Lista de números impares: Crea una lista de los primeros 10 números impares.
impares = [x for x in range(1, 20) if x % 2 != 0]
print(impares)