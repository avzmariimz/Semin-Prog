# 5
while True:
    print("\n1. Pesos a Dólares")
    print("2. Dólares a Pesos")
    print("0. Salir")

    opcion = int(input("Elige una opción: "))

    if opcion == 0:
        print("Programa finalizado.")
        break

    tasa = 17.0  # Puedes cambiarla según el tipo de cambio actual

    if opcion == 1:
        pesos = float(input("Ingresa la cantidad en pesos: "))
        dolares = pesos / tasa
        print("Equivale a:", round(dolares, 2), "dólares")

    elif opcion == 2:
        dolares = float(input("Ingresa la cantidad en dólares: "))
        pesos = dolares * tasa
        print("Equivale a:", round(pesos, 2), "pesos")

    else:
        print("Opción inválida.")