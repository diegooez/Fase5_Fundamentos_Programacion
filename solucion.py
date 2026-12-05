
# Programa: Evaluacion de una videoteca digital

# Matriz de peliculas
peliculas = [
    ["Interestelar", 2014, 8.7, "Ciencia ficcion"],
    ["Duna", 2021, 8.0, "Ciencia ficcion"],
    ["Avatar 2", 2022, 7.6, "Aventura"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["Joker", 2019, 8.4, "Drama"],
    ["Super Mario Bros", 2023, 7.8, "Animacion"],
    ["Dune: Parte Dos", 2024, 8.5, "Ciencia ficcion"]
]

# Criterios de seleccion
calificacion_minima = 8.0
anio_limite = 2020

# Funcion para contar peliculas
def contar_peliculas(matriz, calificacion, anio):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= calificacion and pelicula[1] >= anio:
            contador += 1

    return contador

# Llamado de la funcion
total = contar_peliculas(
    peliculas,
    calificacion_minima,
    anio_limite
)

# Mostrar resultado
print("SISTEMA DE VIDEOTECA DIGITAL")
print("--------------------------------")
print("Calificacion minima:", calificacion_minima)
print("Anio limite:", anio_limite)
print("--------------------------------")
print("Total de peliculas que cumplen los criterios:", total)
