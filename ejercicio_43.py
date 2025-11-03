# Ejercicio 43: Enumeración de elementos en una lista: Crea una lista con cinco nombres. Utiliza un bucle for y la función enumerate() para imprimir la posición y el nombre de cada elemento de la lista, en el formato: Posición X: Nombre.
nombres = ['Ruben', 'Luis', 'Curro', 'Andrés', 'Victor']
for indice, nombre in enumerate(nombres):
    print(f"Posición {indice}: {nombre}")
