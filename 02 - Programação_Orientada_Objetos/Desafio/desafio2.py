linha = list(map(int, input().split()))

crescente = True
decrescente = True

if len(linha) < 2:
    print("misto")
else:
    for i in range(len(linha)-1):
        if linha[i] > linha[ i + 1]:
            crescente = False

        if linha[i] < linha[i + 1]:
            decrescente = False

    if crescente:
        print("crescente")
    elif decrescente:
        print("decrecente")
    else:
        print("misto")