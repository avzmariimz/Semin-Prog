def separar(lista):
    pares = []
    impares = []

    for numero in lista:
        if numero % 2 == 0:
            pares.append(numero)
        else:
            impares.append(numero)

    pares.sort()
    impares.sort()

    return pares, impares


# Programa principal
numeros = [3, 8, 1, 6, 9, 2, 5]
pares, impares = separar(numeros)

print("Pares:", pares)
print("Impares:", impares)