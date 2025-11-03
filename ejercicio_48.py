# Ejercicio 48: Gestión de información de estudiantes (Diccionarios con listas y cadenas): Crea un diccionario que almacene información sobre varios estudiantes, donde la clave sea el nombre del estudiante y el valor sea una lista que contenga su edad y una lista con las asignaturas en las que está inscrito. Utiliza la mayoría de los métodos de diccionarios para:
estudiantes = {"Ruben": [18, ["DWEC", "DAW"]], "Curro": [20, ["DWES", "DAW"]]}
# Agregar un nuevo estudiante
estudiantes["Alvaro"] = [19, ["DWEC", "DWES"]]
# Actualizar asignaturas de un estudiante existente
estudiantes["Ruben"][1].append("DIW")
# Consultar información de un estudiante
print(f"Información de Ruben: Edad - {estudiantes['Ruben'][0]}, Asignaturas - {estudiantes['Ruben'][1]}")
# Eliminar a un estudiante
del estudiantes["Curro"]
# Comprobar si un estudiante existe
print("Alvaro" in estudiantes)
# Obtener todas las claves (nombres de los estudiantes).
print(estudiantes.keys())
# Obtener todos los valores (información de los estudiantes).
print(estudiantes.values())
# Recorrer el diccionario y mostrar la información de cada estudiante.
for nombre, info in estudiantes.items():
    print(f"Estudiante: {nombre}, Edad: {info[0]}, Asignaturas: {', '.join(info[1])}")