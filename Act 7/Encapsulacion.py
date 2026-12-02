class CuentaBancaria:

    def __init__(self, saldo):
        self.__saldo = saldo   # atributo privado

    def depositar(self, cantidad):
        self.__saldo += cantidad

    def mostrar_saldo(self):
        print("Saldo actual:", self.__saldo)

    def __metodo_privado(self):
        print("Este es un método privado")


cuenta = CuentaBancaria(1000)

cuenta.depositar(500)
cuenta.mostrar_saldo()