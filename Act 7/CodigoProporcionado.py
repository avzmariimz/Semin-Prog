class Humano(object):
    def ataca(self):
        print("Puñetazo")


class Robot(Humano):
    def ataca(self):
        print("Espada")
        super().ataca()

    def defiende(self):
        print("Escudo")


class Androide(Humano):
    def ataca(self):
        print("Láser")
        super().ataca()


class T1000(Robot, Androide):
    def ataca(self):
        super().ataca()


x = T1000()
x.ataca()
x.defiende()