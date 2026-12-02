class Empleado:

    def __init__(self):
        self.nombre = input("Ingrese nombre: ")
        self.edad = int(input("Ingrese edad: "))
        self.sueldo = float(input("Ingrese sueldo semanal: "))

    def imprimir(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Sueldo semanal:", self.sueldo)

    def impuestos(self):
        if self.sueldo > 10000 and self.edad > 18:
            print("Debe pagar impuestos")
        else:
            print("No debe pagar impuestos")


# Crear objeto
empleado1 = Empleado()
empleado1.imprimir()
empleado1.impuestos()