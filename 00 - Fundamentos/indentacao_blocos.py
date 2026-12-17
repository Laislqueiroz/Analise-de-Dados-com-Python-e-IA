def sacar(valor):
    saldo = 500


    if saldo >= valor:
        print("Valor sacado!")
    else:
        print("Saldo insuficiente!")

def depositar(valor):
    saldo = 500
    saldo += valor

sacar(100)
depositar(1000)