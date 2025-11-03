# Acaba de descubrir que la mesa no llegará a tiempo para la cena y solo tiene espacio para dos invitados.

    # Empiece con el programa de 17. Añada una línea que imprima un mensaje diciendo que solo puede invitar a dos personas a cenar.
    # Use pop() para eliminar invitados de la lista de uno en uno hasta que solo queden dos. Cada vez que retire un nombre de la lista, imprima un mensaje para esa persona diciendo que lo siente, pero no puede invitarle a cenar.
    # Imprima un mensaje para cada una de las dos personas que quedan en la lista informándoles de que siguen invitados.
    # Use del para borrar los dos últimos nombres de la lista y que se quede vacía. Imprima la lista para asegurarse de que realmente tiene una lista vacía al final del programaa.
lista_cena = ["cristiano ronaldo", "lionel messi", "antony"]
print("hola " + lista_cena[0] + " te invito a cenar")
print("hola " + lista_cena[1] + " te invito a cenar")
print("hola " + lista_cena[2] + " te invito a cenar")
print("he encontrado una mesa más grande")

lista_cena.insert(0, "mbappe")
lista_cena.insert(2, "haaland")
lista_cena.append("modric")

print("hola " + lista_cena[0] + " te invito a cenar")
print("hola " + lista_cena[1] + " te invito a cenar")
print("hola " + lista_cena[2] + " te invito a cenar")
print("hola " + lista_cena[3] + " te invito a cenar")
print("hola " + lista_cena[4] + " te invito a cenar")
print("hola " + lista_cena[5] + " te invito a cenar")

print("solo puedo invitar a dos personas a cenar")
invitado_eliminado = lista_cena.pop()
print("lo siento " + invitado_eliminado + " no puedo invitarte a cenar")
invitado_eliminado = lista_cena.pop()
print("lo siento " + invitado_eliminado + " no puedo invitarte a cenar")
invitado_eliminado = lista_cena.pop()
print("lo siento " + invitado_eliminado + " no puedo invitarte a cenar")
invitado_eliminado = lista_cena.pop()
print("lo siento " + invitado_eliminado + " no puedo invitarte a cenar")

print("hola " + lista_cena[0] + " sigues invitado a cenar")
print("hola " + lista_cena[1] + " sigues invitado a cenar")

del lista_cena[0]
del lista_cena[0]
print(lista_cena)

