#Ejercicio 19: Invitados a la cena: Piense en al menos cinco lugares del mundo que le gustaría visitar.
#Guarde esos lugares en una lista. Asegúrese de no hacerlo en orden alfabético, simplemente imprímala como una lista de Python en bruto.
#Use sorted() para imprimir la lista en orden alfabético sin modificarla realmente.
#Compruebe que la lista sigue en su orden original imprimiéndola.
#Use sorted() para imprimir la lista en orden alfabético inverso sin cambiar el orden de la lista original.
#Compruebe que la lista sigue en su orden original imprimiéndola otra vez.
#Use reverse() para cambiar el orden de la lista. Imprímala para comprobar que el orden ha cambiado.
#Use reverse() para cambiar el orden de la lista de nuevo. Imprímala para comprobar que ha vuelto al orden original.
#Use sort() para cambiar la lista y guardarla en orden alfabético. Imprímala para comprobar que el orden ha cambiado.
#Use sort() para cambiar la lista y guardarla en orden alfabético inverso. Imprímala para comprobar que el orden ha cambiado.
lugares = ['New York', 'Alemania', 'Vietnam', 'Bali', 'Suiza']
print(lugares)
print(sorted(lugares))
print(lugares)
print(sorted(lugares, reverse=True))
print(lugares)
lugares.reverse()
print(lugares)
lugares.reverse()
print(lugares)
lugares.sort()
print(lugares)
lugares.sort(reverse=True)
print(lugares)
valor_base= 500
