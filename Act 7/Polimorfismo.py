class Ave:
    def volar(self):
        print("El ave está volando")


class Avion:
    def volar(self):
        print("El avión está volando")


def iniciar_vuelo(objeto):
    objeto.volar()


ave = Ave()
avion = Avion()

iniciar_vuelo(ave)
iniciar_vuelo(avion)