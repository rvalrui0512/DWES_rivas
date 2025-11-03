# Almacene el nombre de un archivo en una variable y asegúrese de que el nombre incluya la extensión, como .txt o .png. Utilice removesuffix() para mostrar el nombre del archivo sin la extensión, como ocurre con algunos exploradores de archivos.
archivo = "rivasfunciones.imagen"
nombre_sin_extension = archivo.removeprefix("rivas")
print(nombre_sin_extension)  
