#Ejercicio 30: Divisibles por 5: Crea una lista de los números del 1 al 100 que son divisibles por 5.
divisibles_por_5 = [x for x in range(1, 101) if x % 5 == 0]
print(divisibles_por_5)