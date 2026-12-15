while True:
    numero = int(input("Digite um número inteiro: "))

    if numero <=1:
        print("Encerrand=o o programa.")
        break
            
    elif numero % 2 == 0:
       
        print(f"O número {numero} é par.")
        continue
    else:
        print(f"O número {numero} é ímpar.")
        break

