# Nombre: Fernando Javier Peña Rua
# Grupo: 213022A_2201
# Programa: Ingeniería de Sistemas
# Código Fuente: autoría propia
videoteca = [
    ["Inception", 2010, 8.8, "Ciencia Ficción"],
    ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
    ["Dune", 2021, 8.0, "Ciencia Ficción"],
    ["The Batman", 2022, 7.8, "Acción"],
    ["Oppenheimer", 2023, 8.6, "Drama"],
    ["Toy Story", 1995, 8.3, "Animación"],
    ["Parasite", 2019, 8.5, "Suspense"]
]
def contar_titulos_populares(matriz, umbral_calificacion, anio_limite):
    contador = 0
    
    for pelicula in matriz:
        anio = pelicula[1]
        calificacion = pelicula[2]
        
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1
            
    return contador

calificacion_minima = 7.0
anio_minimo = 1995

total_encontrados = contar_titulos_populares(videoteca, calificacion_minima, anio_minimo)

print("=== REPORTE DE VIDEOTECA DIGITAL ===")
print(f"Criterios: Calificación >= {calificacion_minima} y Año >= {anio_minimo}")
print(f"Total de películas que cumplen los criterios: {total_encontrados}")