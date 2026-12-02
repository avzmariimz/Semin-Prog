class Punto:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def cuadrante(self):

        if self.x > 0 and self.y > 0:
            print("Primer cuadrante")

        elif self.x < 0 and self.y > 0:
            print("Segundo cuadrante")

        elif self.x < 0 and self.y < 0:
            print("Tercer cuadrante")

        elif self.x > 0 and self.y < 0:
            print("Cuarto cuadrante")

        elif self.x == 0 and self.y == 0:
            print("El punto está en el origen")


punto1 = Punto(4, -2)
punto1.cuadrante()