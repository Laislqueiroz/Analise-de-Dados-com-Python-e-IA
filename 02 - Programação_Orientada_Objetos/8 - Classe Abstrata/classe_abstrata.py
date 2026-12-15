from abc import ABC, abstractmethod, abstractproperty

class controle_remoto(ABC):
    @abstractmethod
    def ligar(self):
        pass

    @abstractmethod
    def desligar(self):
        pass

    @property
    @abstractproperty   
    def marca(self):
        pass

class controle_tv(controle_remoto):
    def ligar(self):
        print("Ligando a TV... \n Tv Ligada!")

    def desligar(self):
        print("Deligando a Tv... \n TV desligada!")

    @property
    def marca(self):
        return "LG"

class controle_ar(controle_remoto):
    def ligar(self):
        print("Ligando o Ar Condicionado... \n Ar Ligadao!")

    def desligar(self):
        print("Deligando o Ar Condicionado... \n Ar desligado!")
    @property
    def marca(self):
        return "Samsung"


c1 = controle_tv()
c1.ligar()
c1.desligar()
print(c1.marca)

c2 = controle_ar()
c2.ligar()
c2.desligar()
print(c2.marca)