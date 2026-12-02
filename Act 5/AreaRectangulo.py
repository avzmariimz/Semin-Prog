def area_rectangulo(base, altura):
    return base * altura


# Programa principal
base = float(input("Ingrese la base: "))
altura = float(input("Ingrese la altura: "))

area = area_rectangulo(base, altura)
print("El área del rectángulo es:", area)