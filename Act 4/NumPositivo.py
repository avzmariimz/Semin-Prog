# 4
numero = int(input("Ingresa un número entero positivo: "))

if numero >= 0:
    for i in range(numero, -1, -1):
        if i > 0:
            print(i, end=",")
        else:
            print(i)
else:
    print("Debes ingresar un número positivo.")