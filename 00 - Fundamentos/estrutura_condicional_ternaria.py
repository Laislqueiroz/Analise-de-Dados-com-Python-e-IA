saldo = 2000
saque = 1000

status = "Sucesso" if saldo >= saque else "Falha"

print(f"Saque: {status} ao realizar o saque de R$ {saque:.2f}. Saldo atual: R$ {saldo-saque:.2f}. ")