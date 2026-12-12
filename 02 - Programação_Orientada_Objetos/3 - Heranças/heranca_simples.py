class veiculo:
    def __init__(self, cor, placa, numero_rodas):
        self.cor = cor
        self.placa = placa
        self.numero_rodas = numero_rodas

    def ligar(self):
        print("Ligando o veículo")

    def __str__(self):
        return f"{self.__class__.__name__}: {', '.join([f'{chave}={valor}' for chave, valor in self.__dict__.items()])}"


class moto(veiculo):
    pass

class carro(veiculo):
    pass

class caminhao(veiculo):
    def __init__(self, carregado, cor, placa, numero_rodas):
        super().__init__(cor, placa, numero_rodas)
        self.carregado = carregado

    def estar_carregado(self):
         print(f"{'Sim' if self.carregado else 'Não'} estou carregado")

moto1 = moto("vermelha", "ABC-1234", 2)
#moto1.ligar()

carro1 = carro("azul", "XYZ-5678", 4)
#carro1.ligar()

caminhao1 = caminhao(True, "preto", "LMN-9012", 6)
#caminhao1.ligar()
#caminhao1.estar_carregado()

print(moto1, carro1, caminhao1, sep="\n")
