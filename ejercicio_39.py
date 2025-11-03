#Ejercicio 39: Conteo de vocales: Escribe un programa que reciba una cadena de texto por parte del usuario e itere sobre ella utilizando un bucle for. El programa debe contar cuántas vocales (a, e, i, o, u) tiene la cadena.
texto = input("Introduce una cadena de texto: ")
vocales = "aeiouAEIOU"
sumatorio = 0
for letra in texto:
    if letra in vocales:
        sumatorio += 1
print("El número de vocales en la cadena es:", sumatorio)