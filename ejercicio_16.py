# Acaba de enterarse de que uno de sus invitados no podrá asistir, así que tiene que enviar un nuevo juego de invitaciones. Tendrá que pensar en otra persona para invitar.

    # Empiece con el programa del ejercicio 15. Añada una llamada a print() al final del programa indicando el nombre del invitado que no puede asistir.
    # Modifique la lista sustituyendo el nombre del invitado que no puede venir por el de otra persona a la que va a invitar en su lugar.
    # Imprima un segundo grupo de mensajes de invitación, uno para cada persona que haya en la lista ahora.
lista_cena = ["cristiano ronaldo", "lionel messi", "antony"]

print("hola " + lista_cena[0] + " te invito a cenar")
print("hola " + lista_cena[1] + " te invito a cenar")
print("hola " + lista_cena[2] + " te invito a cenar")

print(lista_cena[1] + " no puede venir a cenar")

lista_cena[1] = "neymar"

print("hola " + lista_cena[0] + " te invito a cenar")
print("hola " + lista_cena[1] + " te invito a cenar")
print("hola " + lista_cena[2] + " te invito a cenar")

