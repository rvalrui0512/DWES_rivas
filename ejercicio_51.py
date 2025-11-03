#Ejercicio 51 Concurso de chirigotas
#En la ciudad de Cádiz, los carnavales son famosos por sus "chirigotas" y el concurso del COAC que se celebran en el Gran Teatro Falla de Cádiz, los grupos que participan se dividen en cuatro modalidades: chirigotas, comparsas, coros y cuartetos. Cada agrupación recibe puntuaciones en distintas fases del concurso: preliminares, cuartos, semifinal y final. En cada fase, cada agrupación es puntuada por un jurado compuesto por cuatro miembros, por lo que se dispone de 4 puntuaciones para cada fase.
#Tu tarea es escribir una función que acepte un diccionario con las modalidades de los grupos (chirigotas, comparsas, coros, cuartetos). Para cada modalidad, tendrás un diccionario con las agrupaciones de esa categoría, donde las claves serán los nombres de las agrupaciones y los valores serán diccionarios de fases (preliminares, cuartos, semifinal, final). En cada fase, las puntuaciones serán listas de 4 números (una por cada miembro del jurado).
#La función debe calcular la media de las puntuaciones de cada agrupación para cada fase (promediando las 4 puntuaciones de los miembros del jurado) y luego calcular la media general de todas las fases en las que participó la agrupación.
#Usa la función map para redondear las puntuaciones a dos decimales antes de calcular las medias, y devuelve un nuevo diccionario con las agrupaciones y sus medias de puntuación total.
#Documenta la función y permite agregar puntuaciones adicionales usando args para fases específicas.
def calcula_media_puntuaciones(grupos, **kwargs):
    """
    Calcula la media de las puntuaciones de las agrupaciones en un concurso de carnaval y muestra los resukltados de forma organizada.

    Parámetros:
    grupos (dict): Diccionario con las modalidades de los grupos y sus puntuaciones.
    kwargs: 
        ag (str, opcional): Nombre de la agrupación para agregar puntuaciones adicionales.
        fase (str,opcional): Fase específica para agregar puntuaciones adicionales.
        puntuaciones (list): Lista de puntuaciones adicionales a agregar.

    Retorna:
    dict: Diccionario con las agrupaciones y sus medias de puntuación total.
    """
#diccionario del resultado, kwargs de los parametros opcionales, 3 for, principal clave valor primera seccion con print, 
#segundo clave valor confirmamos que el kwarg existe y no es none y confirmamos que el nombre de la agrupacion es igual al del kwarg(se lo hemos dado al final del codigo,si no es asi no entra, si es asi, comprobamos que el kwarg de la fase existe en las fases de la agrupacion(mismo proceso que antes)si existe, meteremmos esa fase con .extend en las fases de el parametro, si no existe, la creamos con las puntuaciones adicionales. 
#tercer for, clave valor de fases y puntuaciones, creando antes una lista de las medias, redondeamos con lambda y map las puntuaciones, calculaos la media de la fase, la añadimos a la lista de medias de fases(.append(media_fase)), print de la fase, puntuaciones redondeadas y media de la fase. 
#fuera del for de fases, calculamos la media total dividiendo la suma de las medias de fases entre la longitud de las medias de fases, añadimos al diccionario resultado la agrupacion con su media total redondeada a 2 decimales, print de la agrupacion y su media total. 
#fuera del for principal, return del diccionario resultado.)
    resultado = {}  

    ag_nombre = kwargs.get("ag", None)
    fase_nombre = kwargs.get("fase", None)
    puntuaciones_adicionales = kwargs.get("puntuaciones", None)

    print("resultados del concutso COAC:")

    for modalidad, agrupaciones in grupos.items():
        print(f"\nModalidad: {modalidad.upper()}") 

        for agrupacion, fases in agrupaciones.items():
            if ag_nombre and agrupacion.lower() == ag_nombre.lower():
                if fase_nombre and puntuaciones_adicionales:
                    if fase_nombre in fases:
                        fases[fase_nombre].extend(puntuaciones_adicionales)
                    else:
                        fases[fase_nombre] = puntuaciones_adicionales
            
            medias_fases = []
            for fase, puntuaciones in fases.items():
                puntuaciones_redondeadas = list(map(lambda x: round(x, 2), puntuaciones))
                media_fase = sum(puntuaciones_redondeadas) / len(puntuaciones_redondeadas)
                medias_fases.append(media_fase)
                print(f"  Fase: {fase}, Puntuaciones: {puntuaciones_redondeadas}, Media: {round(media_fase, 2)}")

            media_total = sum(medias_fases) / len(medias_fases)
            resultado[agrupacion] = round(media_total,2)
            print(f"Agrupación: {agrupacion}, Media Total: {media_total}")
    return resultado

grupos = {
    "chirigotas": {
        "Los Yesterday": {
            "preliminares": [9.1, 9.3, 9.0, 9.2],
            "cuartos": [9.4, 9.2, 9.1, 9.3],
            "semifinal": [9.6, 9.5, 9.4, 9.5],
            "final": [9.7, 9.6, 9.8, 9.7]
        },
        "Er Chele Vara": {
            "preliminares": [8.5, 8.6, 8.7, 8.9],
            "cuartos": [8.9, 8.8, 8.6, 8.7]
        }
    },
    "comparsas": {
        "Los Ángeles Caídos": {
            "preliminares": [9.5, 9.6, 9.7, 9.8],
            "cuartos": [9.7, 9.6, 9.8, 9.9],
            "semifinal": [9.8, 9.9, 9.8, 9.9],
            "final": [9.9, 9.9, 9.8, 9.8]
        },
        "Los Millonarios": {
            "preliminares": [9.3, 9.4, 9.5, 9.6],
            "cuartos": [9.6, 9.5, 9.7, 9.8],
            "semifinal": [9.7, 9.6, 9.7, 9.8]
        }
    },
    "coros": {
        "La Trinidad": {
            "preliminares": [9.0, 9.1, 9.2, 9.3],
            "cuartos": [9.3, 9.4, 9.5, 9.6],
            "semifinal": [9.5, 9.6, 9.7, 9.8],
            "final": [9.7, 9.8, 9.9, 9.8]
        },
        "El Batallón Fletilla": {
            "preliminares": [8.8, 8.9, 9.0, 9.1],
            "cuartos": [9.0, 9.1, 9.2, 9.3],
            "semifinal": [9.2, 9.3, 9.4, 9.5]
        }
    },
    "cuartetos": {
        "Tres notas Musicales": {
            "preliminares": [9.2, 9.3, 9.1, 9.4],
            "cuartos": [9.4, 9.5, 9.3, 9.6],
            "semifinal": [9.5, 9.6, 9.7, 9.6],
            "final": [9.7, 9.8, 9.6, 9.7]
        },
        "Ser o no Ser": {
            "preliminares": [8.7, 8.8, 8.9, 8.6],
            "cuartos": [8.9, 9.0, 8.8, 8.9]
        }
    }
}

# Ejemplo de uso:
calcula_media_puntuaciones(grupos, ag="Los yesterday",  fase="final")
calcula_media_puntuaciones(grupos, ag="Los yesterday")
print(calcula_media_puntuaciones(grupos,ag="Los millonarios", fase="final", puntuaciones=[9.9, 10.0, 9.8, 9.7]))