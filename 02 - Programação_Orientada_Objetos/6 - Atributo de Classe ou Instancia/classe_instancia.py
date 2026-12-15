class Estudante:
    # Atributo de classe
    escola = "Universidade XYZ"

    def __init__(self, nome, matricula):
        # Atributos de instância
        self.nome = nome
        self.matricula = matricula

    def __str__(self):
        return f"Nome: {self.nome}, Matrícula: {self.matricula}, Escola: {Estudante.escola}"

def exibir(*objts):
    for obj in objts:
     print(obj)

# Criando instâncias da classe Estudante
estudante1 = Estudante("Alice", "12345")    
estudante2 = Estudante("Bob", "67890")
exibir(estudante1, estudante2)


estudante1.matricula = "54321"  # Alterando o atributo de instância 'matricula' do estudante1
estudante3 = Estudante("Charlie", "02030")
Estudante.escola = "DIO"  # Alterando o atributo de classe 'escola' para todos os objetos da classe Estudante
exibir(estudante1, estudante2, estudante3)  # Chamando o método exibir com múltiplos objetos