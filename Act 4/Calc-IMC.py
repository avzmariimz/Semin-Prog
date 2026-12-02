# 6 - IMC con clasificación OMS
import os

while True:
    print("\n--- CALCULADORA DE IMC ---")

    peso = float(input("Ingresa tu peso en kg: "))
    altura = float(input("Ingresa tu altura en metros: "))

    imc = peso / (altura ** 2)
    imc_redondeado = round(imc, 2)

    print("\nTu índice de masa corporal es:", imc_redondeado)

    # Clasificación según la imagen
    if imc < 18.5:
        clasificacion = "Bajo peso"
        descripcion = "Delgado"

    elif 18.5 <= imc <= 24.9:
        clasificacion = "Adecuado"
        descripcion = "Aceptable"

    elif 25.0 <= imc <= 29.9:
        clasificacion = "Sobrepeso"
        descripcion = "Sobrepeso"

    elif 30.0 <= imc <= 34.9:
        clasificacion = "Obesidad grado 1"
        descripcion = "Obesidad"

    elif 35.0 <= imc <= 39.9:
        clasificacion = "Obesidad grado 2"
        descripcion = "Obesidad"

    else:  # mayor a 40
        clasificacion = "Obesidad grado 3"
        descripcion = "Obesidad"

    print("Clasificación OMS:", clasificacion)
    print("Descripción popular:", descripcion)

    opcion = input("\n¿Deseas calcular nuevamente? (s/n): ")

    if opcion.lower() != "s":
        print("Programa finalizado.")
        break

    os.system("cls")  # Windows
    # En Mac/Linux usar: os.system("clear")