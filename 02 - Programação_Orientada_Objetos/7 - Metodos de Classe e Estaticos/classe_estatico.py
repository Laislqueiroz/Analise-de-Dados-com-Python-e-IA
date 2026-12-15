class Pessoa:
    def __init__(self, nome = None, idade = None):
        self.nome = nome
        self.idade = idade

    @classmethod
    def criar_pessoa(cls, nome, ano, mes, dia):
        # Lógica para calcular a idade com base na data de nascimento
        idade = 2024 - ano  # Exemplo simples, sem considerar mês e dia
        return cls(nome, idade)
       

    @staticmethod
    def validar_idade(idade):
        return idade >= 18

p = Pessoa.criar_pessoa("João", 1990, 5, 15)
print(f"Nome: {p.nome}, Idade: {p.idade}")

print(Pessoa.validar_idade(20))  # Retorna True
print(Pessoa.validar_idade(17))  # Retorna False