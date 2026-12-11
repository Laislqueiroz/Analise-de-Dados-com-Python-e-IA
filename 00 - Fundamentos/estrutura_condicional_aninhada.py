conta_normal = True
conta_universitaria = False
conta_especial = False

saldo =25000
saque= 5000
cheque_especial = 10000

if conta_normal:
    if saldo >= saque:
        saldo -= saque
        print("Saque realizado com sucesso!")
    elif saque <= (saldo + cheque_especial):
        print("Saque realizado com uso de cheque especial!")
    else:
        print("Saldo insuficiente para realizar o saque.")

elif conta_universitaria:
    if saldo >= saque:
        print("Saque realizado com sucesso!")
    else:
        print("Saldo insuficiente para realizar o saque.")

elif conta_especial:
        print("Conta especial selecionada!")
else:
       print("O sistema não reconheceu o tipo de conta.")