class Passaro:
    def voar(self):
        print("O pássaro está voando.")

class Pardal(Passaro):
    def voar(self):
         super().voar()

class Avestruz(Passaro):
    def voar(self):
        print("O avestruz não pode voar.")

# Exemolo do uso de herança para ganhar o metodo voar da classe Passaro, mas com comportamento diferente para cada subclasse.

class aviao(Passaro):
    def voar(self):
        print("O avião está voando.")

def planejar_voo(obj):
    obj.voar()


p1 = Pardal()
p2 = Avestruz()

planejar_voo(p1)  # Saída: O pássaro está voando.
planejar_voo(p2)  # Saída: O avestruz não pode voar.
planejar_voo(aviao())  # Saída: O avião está voando.