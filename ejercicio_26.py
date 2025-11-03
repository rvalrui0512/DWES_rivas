#Ejercicio 26: Primeras letras con List comprehensions: Crea una lista de las primeras letras de cada palabra en una lista de palabras usando list comprehension.
palabras = ["hola", "adios", "ruben"]
primeras_letras = [palabra[0] for palabra in palabras]
print(primeras_letras)