maior_idade = 18
idade_especial = 17

idade = int(input("Informe a Idade: "))

if idade >= maior_idade:
    print("Maior de Idade: Pode tirar cnh!")

elif idade == idade_especial:
    print("Pode fazer aular teorica, mas não pode tirar cnh")

else:
    print("Ainda não pode tirar cnh!")
