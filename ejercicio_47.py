#Ejercicio 47: Eliminar duplicados de una lista usando sets: Uno de los usos más comunes de los sets es eliminar duplicados de una lista, ya que los sets no permiten elementos duplicados. En este ejercicio, te mostraré cómo convertir una lista con elementos duplicados en un set para eliminar los duplicados, y luego volver a convertirlo en una lista si lo deseas.
#solución:
#Crea una lista con algunos números, incluyendo duplicados.
#Convierte la lista en un set para eliminar los duplicados.
#Convierte el set nuevamente en una lista para conservar el tipo de dato original.
#Muestra la lista original y la lista sin duplicados.
lista_con_duplicados = [1, 2, 2, 3, 4, 4, 5]
set_sin_duplicados = set(lista_con_duplicados)
lista_sin_duplicados = list(set_sin_duplicados)