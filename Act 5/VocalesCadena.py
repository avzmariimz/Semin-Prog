def contar_vocales(texto):
    vocales = "aeiouAEIOU"
    contador = 0

    for letra in texto:
        if letra in vocales:
            contador += 1

    return contador


# Programa principal
cadena = input("Ingrese una cadena: ")
print("Cantidad de vocales:", contar_vocales(cadena))