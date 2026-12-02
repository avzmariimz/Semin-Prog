def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc


def factorial(x):
    resultado = 1
    for i in range(1, x + 1):
        resultado *= i
    return resultado