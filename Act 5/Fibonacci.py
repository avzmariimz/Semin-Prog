def fibonacci(limite):
    serie = []
    a, b = 0, 1

    while a <= limite:
        serie.append(a)
        a, b = b, a + b

    return serie


# Programa principal
numero = int(input("Ingrese el límite: "))
print("Serie Fibonacci:", fibonacci(numero))