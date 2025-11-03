# Ejercicio 36: Condicional con if-elif-else: Escribe un programa que pida una nota (entre 0 y 10) y muestre el tipo de calificación según la siguiente tabla:
# 0-4: Suspenso
# 5-6: Aprobado
# 7-8: Notable
# 9-10: Sobresaliente
nota = float(input("Introduce una nota entre 0 y 10: "))
if 0 <= nota <= 4:
    print("Suspenso")
elif 5 <= nota <= 6:
    print("Aprobado")
elif 7 <= nota <= 8:
    print("Notable")
elif 9 <= nota <= 10:
    print("Sobresaliente")
else:
    print("esta nota no se puede introducir. por favor, introduce una nota entre 0 y 10.")

