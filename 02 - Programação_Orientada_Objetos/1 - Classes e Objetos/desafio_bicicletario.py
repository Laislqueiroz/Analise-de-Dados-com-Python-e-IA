class Bicicleta:
    def __init__(self, cor, modelo, ano, valor):
        self.cor = cor
        self.modelo = modelo
        self.ano = ano
        self.valor = valor

    def buzinar(self):
        print("Buzinando a bicicleta!")

    def parar(self):
        print("Parando a bicicleta!")   

    def correr(self):
        print("Correndo com a bicicleta!")

    #def __str__(self):
       # return f"Cor: {self.cor}, Modelo: {self.modelo}, Ano: {self.ano}, Valor: {self.valor}"

    def __str__(self):
      return F"{self.__class__.__name__}: {', '.join([f'{key}={value}' for key, value in self.__dict__.items()])}"

b1= Bicicleta("vermelha", "caloi", 2020, 1500)

b1.correr()
b1.buzinar()
b1.parar()
print(b1.cor, b1.modelo, b1.ano, b1.valor)

b2 = Bicicleta("azul", "monark", 2021, 2000)
b2.buzinar()
print(b2)
