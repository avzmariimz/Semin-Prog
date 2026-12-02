def dibujar_rectangulo(anchura, altura):
    for i in range(altura):
        for j in range(anchura):
            print("*", end=" ")
        print()


# Programa principal
ancho = int(input("Ingrese la anchura: "))
alto = int(input("Ingrese la altura: "))

dibujar_rectangulo(ancho, alto)