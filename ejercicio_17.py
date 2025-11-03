#Acaba de encontrar una mesa más grande, así que dispone de más espacio. Piense en otros tres invitados más.

    # Empiece con el programa del ejercicio 15 o 16. Añada una llamada a print() al final para informar a la gente de que ha encontrado una mesa de comedor más grande.
    # Use insert() para añadir un nuevo invitado al principio de la lista.
    # Use insert() para añadir un nuevo invitado en mitad de la lista.
    # Use append() para añadir un nuevo invitado al final de la lista.
    # Imprima un nuevo juego de mensajes de invitación, uno para cada persona que haya en la lista ahora.
lista_cena = ["cristiano ronaldo", "lionel messi", "antony"]

print("hola " + lista_cena[0] + " te invito a cenar")
print("hola " + lista_cena[1] + " te invito a cenar")
print("hola " + lista_cena[2] + " te invito a cenar")

print(lista_cena[1] + " no puede venir a cenar")
lista_cena[1] = "neymar"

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



