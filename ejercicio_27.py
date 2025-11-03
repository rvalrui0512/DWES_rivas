#Ejercicio 27: Conversión de temperatur con List comprehensions: Convierte una lista de temperaturas en grados Celsius a grados Fahrenheit usando una list comprehension.
temperaturas_celsius = [0, 20, 37, 100]
temperaturas_fahrenheit = []

for temp in temperaturas_celsius:
    fahrenheit = (temp * 9/5) + 32
    temperaturas_fahrenheit.append(fahrenheit)

print(temperaturas_fahrenheit)
