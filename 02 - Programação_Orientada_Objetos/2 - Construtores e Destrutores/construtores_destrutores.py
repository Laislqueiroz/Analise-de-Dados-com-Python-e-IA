class Cachorro:
    def __init__(self, nome, raca, acordado=True):
        self.nome = nome
        self.raca = raca
        self.acordado = acordado

    def __del__(self):
        print(f"{self.nome} foi destruído.")

    def falar(self):
        print("au au")
    
    def criar_dog(self):
        c = Cachorro("Fyo", "Vira-Lata")
        print(f"{c.nome} da raça {c.raca} foi criado.")

c = Cachorro("Rex", "Labrador")
c.falar()
c.criar_dog()