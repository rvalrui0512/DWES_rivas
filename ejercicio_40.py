# Ejercicio 40: Multiplicación de elementos de dos listas: Crea dos listas con cinco números enteros cada una. Luego, utilizando un bucle for y la función zip(), crea una nueva lista que contenga la multiplicación de los elementos de las dos listas en las mismas posiciones
lista1 = [1, 2, 3, 4, 5]
lista2 = [6, 7, 8, 9, 10]
lista_multiplicada = []
for a, b in zip(lista1, lista2):
    lista_multiplicada.append(a * b)
print("La lista resultante de la multiplicación es:", lista_multiplicada)