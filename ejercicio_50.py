#Ejercicio 50: Análisis de vinos de Jeré En la ciudad de Jerez, el vino es un elemento fundamental de la cultura. Necesitamos una función que analice una lista de nombres de vinos y devuelva cuántos de esos nombres contienen la palabra "Sherry". La función debe aceptar una lista de nombres de vinos y retornar un diccionario donde las claves sean los nombres de los vinos y los valores sean True si contienen la palabra "Sherry", o False si no la contienen.

vinos_jerez = ["Sherry Classic", "Vino Blanco", "Fino SHERRY", "Moscatel", "ShErry Cream"]
def analiza_vinos(vinos):
    resultado = {}
    for vino in vinos:
        contiene_sherry = "SHERRY" in vino.upper()
        resultado[vino] = contiene_sherry
    return resultado
print(analiza_vinos(vinos_jerez))