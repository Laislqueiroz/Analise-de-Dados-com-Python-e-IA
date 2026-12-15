class conta:
    def __init__(self, numero, titular, saldo, limite):
        self.__numero = numero
        self.__titular = titular
        self.__saldo = saldo
        self.__limite = limite

    def depositar(self, valor):
        # ...abs
        self.__saldo += valor

    def sacar(self, valor):
        # ...abs
        if self.__saldo >= valor:
            self.__saldo -= valor

    def extrato(self):
        return self.__saldo

conta1 = conta(123, "João", 1000, 5000)
print(conta1._conta__saldo)  # Acessando o saldo diretamente (não recomendado)
conta1.depositar(500)
print(conta1.extrato()) 