#Ejercicio 49: Inventario de una tienda (Diccionarios con enteros, listas y otros diccionarios): Crea un diccionario que almacene el inventario de una tienda, donde la clave es el nombre del producto y el valor es otro diccionario que contiene el precio, la cantidad disponible y una lista de reseñas (puntuaciones) que ha recibido ese producto. Utiliza la mayoría de los métodos de diccionarios para:
inventario = {
    "Laptop": {"precio": 1000, "cantidad": 5, "reseñas": [5, 4, 5]},
    "Smartphone": {"precio": 500, "cantidad": 10, "reseñas": [4, 4, 3]},
}
#Agregar un nuevo producto al inventario.
inventario["Tablet"] = {"precio": 300, "cantidad": 7, "reseñas": [5, 5, 4]}
#Actualizar el precio y la cantidad de un producto.
inventario["Laptop"]["precio"] = 950
inventario["Laptop"]["cantidad"] += 2
#Consultar la información de un producto específico.
print(f"Información de la Laptop: {inventario['Laptop']}")
#Eliminar un producto del inventario.
del inventario["Smartphone"]
#Comprobar si un producto está en el inventario.
print("Tablet" in inventario)
#Obtener todas las claves (nombres de los productos).
print(inventario.keys())
#Obtener todos los valores (información de los productos).
print(inventario.values())
#Recorrer el inventario y mostrar la información de cada producto.
for producto, info in inventario.items():
    print(f"Producto: {producto}, Información: {info}")