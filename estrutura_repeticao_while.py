opc = -1

while opc != 0:
    opc = int(input("[1] Sacar \n [2] Extrato \n [0] Sair\n"))

    if opc == 1:
        print("Sacando...")
    elif opc == 2:
        print("Exibir extrato...")

else:
    print("Até Logo!")