# Ejercicio 41: Imprimir una tabla de multiplicar: Escribe un programa que pida al usuario un número entero y luego imprima la tabla de multiplicar de ese número (del 1 al 10), usando un bucle for.
numero = int(input("Introduce un número entero para ver su tabla de multiplicar: "))
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
    