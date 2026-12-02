# 7 - Factorial recursivo con menú

def fact_number(n):
    if n == 0:
        return 1
    else:
        return n * fact_number(n - 1)


while True:
    print("\n--- CALCULADORA DE FACTORIAL ---")
    print("1. Calcular factorial")
    print("0. Salir")

    opcion = int(input("Elige una opción: "))

    if opcion == 0:
        print("Programa finalizado.")
        break

    if opcion == 1:
        n = int(input("Insert a number: "))

        if n < 0:
            print("No existe factorial para números negativos.")
        else:
            print("Factorial:", fact_number(n))

    else:
        print("Opción inválida.")