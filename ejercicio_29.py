#Ejercicio 29: Múltiplos de 3 con range(): Usa la función range() para crear una lista de los múltiplos de 3 del 3 al 30.
multiplos_de_3 = [x for x in range(3, 31) if x % 3 == 0]
print(multiplos_de_3)