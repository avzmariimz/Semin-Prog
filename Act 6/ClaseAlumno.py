class Alumno:

    def __init__(self, nombre, calificacion):
        self.nombre = nombre
        self.calificacion = calificacion

    def imprimir(self):
        print("Nombre:", self.nombre)
        print("Calificación:", self.calificacion)

    def resultado(self):
        self.imprimir()
        if self.calificacion >= 60:
            print("El alumno ha aprobado")
        else:
            print("El alumno no ha aprobado")


# Crear objeto
alumno1 = Alumno("Juan", 75)
alumno1.resultado()