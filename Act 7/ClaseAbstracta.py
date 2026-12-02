from abc import ABC, abstractmethod

# Clase abstracta
class Animal(ABC):

    @abstractmethod
    def hacer_sonido(self):
        pass


# Clase hija
class Perro(Animal):

    def hacer_sonido(self):
        print("El perro ladra")


# Clase hija
class Gato(Animal):

    def hacer_sonido(self):
        print("El gato maulla")


# Uso de las clases
perro = Perro()
gato = Gato()

perro.hacer_sonido()
gato.hacer_sonido()