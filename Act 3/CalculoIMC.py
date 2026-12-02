# Programa 5: IMC
peso = float(input("Ingresa tu peso en kg: "))
altura = float(input("Ingresa tu estatura en metros: "))

imc = peso / (altura ** 2)
imc_redondeado = round(imc, 2)

print("Tu índice de masa corporal es", imc_redondeado)

if imc < 18.5:
    print("Bajo peso")
elif 18.5 <= imc < 25:
    print("Peso normal")
elif 25 <= imc < 30:
    print("Sobrepeso")
else:
    print("Obesidad")