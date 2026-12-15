class pessoa:
    def __init__(self, nome, ano_nasc):
        self.__nome = nome
        self.__ano_nasc = ano_nasc

    @property
    def nome(self):
        return self.__nome

    @property
    def idade(self):
        _ano_atual = 2026
        return _ano_atual - self.__ano_nasc

    #def get_nome(self):
      #  return self.__nome

    #def get_idade(self):
      #  _ano_atual = 2026
       # return _ano_atual - self.__ano_nasc


pessoa1 = pessoa("João", 1997)
print(f"Nome: {pessoa1.nome}\tIdade: {pessoa1.idade}")
#print(f"Nome: {pessoa1.get_nome()}\tIdade: {pessoa1.get_idade()}")