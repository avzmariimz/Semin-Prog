# Programa 1: Conversión de moneda
tasa_cambio = 17.0  # Ejemplo: 1 dólar = 17 pesos (puedes cambiarlo)

print("1. Pesos a Dólares")
print("2. Dólares a Pesos")
opcion = int(input("Elige una opción: "))

if opcion == 1:
    pesos = float(input("Ingresa la cantidad en pesos: "))
    dolares = pesos / tasa_cambio
    print("Equivalente en dólares:", dolares)
elif opcion == 2:
    dolares = float(input("Ingresa la cantidad en dólares: "))
    pesos = dolares * tasa_cambio
    print("Equivalente en pesos:", pesos)
else:
    print("Opción no válida")