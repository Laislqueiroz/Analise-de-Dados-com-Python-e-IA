primeiro = int(input("Digite o primeiro número inteiro: "))
segundo = int(input("Digite o segundo número inteiro: "))
terceiro = int(input("Digite o terceiro número inteiro: "))


if primeiro < segundo and primeiro < terceiro and segundo < terceiro:
    print(f"os numeros: {primeiro}, {segundo} e {terceiro} estão em ordem CRESCENTE!")

elif primeiro > segundo and primeiro > terceiro and segundo > terceiro:
    print(f"os numeros: {primeiro}, {segundo} e {terceiro} estão em ordem DECRESCENTE!")

else:
    print(f"os numeros: {primeiro}, {segundo} e {terceiro} estão DESORDENADOS!")
