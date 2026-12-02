# Programa 10: Grupos A y B
apellido = input("Ingresa tu apellido paterno: ").upper()
sexo = input("Ingresa tu sexo (M/F): ").upper()

if (sexo == "F" and apellido < "M") or (sexo == "M" and apellido > "N"):
    print("Perteneces al Grupo A")
else:
    print("Perteneces al Grupo B")