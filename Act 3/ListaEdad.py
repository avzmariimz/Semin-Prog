# Programa 11: Lista de tuplas
personas = []
mayores = []

cantidad = int(input("¿Cuántas personas deseas registrar?: "))

for i in range(cantidad):
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    personas.append((nombre, edad))

for persona in personas:
    if persona[1] >= 18:
        mayores.append(persona[0])

print("Personas mayores de edad:", mayores)