#Ejercicio 45: Creación de un set y operaciones básicas: Crea un set con los números del 1 al 5 y realiza las siguientes operaciones:
#Añade el número 6 al set.
#Elimina el número 3 del set.
#Muestra si el número 2 está en el set.
#Muestra los elementos del set después de cada operación.
mi_set = {1, 2, 3, 4, 5}
print(mi_set)
mi_set.add(6)
print(mi_set)
mi_set.remove(3)
print(mi_set)
print(2 in mi_set)