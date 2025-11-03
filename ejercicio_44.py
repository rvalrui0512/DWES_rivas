#Ejercicio 44: Desempaquetado de tuplas: Dada la tupla (10, 20, 30), realiza las siguientes operaciones:
#Asigna sus valores a las variables a, b, y c usando desempaquetado de tuplas.
#Intercambia los valores de a y b sin usar una variable temporal.
#Muestra los valores finales de a, b, y c.
tupla = (10, 20, 30)
a, b, c = tupla
a, b = b, a
print(a, b, c)