# Pide al usuario que ingrese una frase larga. Luego, pide que ingrese dos números para seleccionar una subcadena desde el índice de inicio hasta el índice de fin, e imprime la subcadena seleccionada.
frase = input("introduce una frase larga: ")
numero_1 = int(input("introduce un numero: "))
numero_2 = int(input("introduce otro numero: "))
print(frase[numero_1:numero_2])