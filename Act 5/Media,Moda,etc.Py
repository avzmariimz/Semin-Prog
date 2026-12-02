import statistics

def estadisticas(lista):
    resultado = {
        'media': statistics.mean(lista),
        'moda': statistics.mode(lista),
        'mediana': statistics.median(lista),
        'varianza': statistics.variance(lista),
        'desviacion_tipica': statistics.stdev(lista)
    }

    return resultado


# Programa principal
datos = [1, 2, 3, 4, 5]
print(estadisticas(datos))