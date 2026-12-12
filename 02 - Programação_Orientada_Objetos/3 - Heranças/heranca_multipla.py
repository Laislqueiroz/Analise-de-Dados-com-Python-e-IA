class Animal:
    def __init__(self, nro_patas):
        self.nro_patas = nro_patas

    def _str__(self):
        return f"{self.__class__.__name__}: {', '.join(f'{k}={v}' for k, v in self.__dict__.items())}"
    
class Mamifero(Animal):
    def __init__(self, cor_pelo, **kw):
        super().__init__(**kw)
        self.cor_pelo = cor_pelo

class Ave(Animal):
    def __init__(self, cor_bico, **kw):
        super().__init__(**kw)
        self.cor_bico = cor_bico

class Gato(Mamifero):
    pass

class orito(Mamifero, Ave):
    def __init__(self, cor_pelo, cor_bico, **kw):
        super().__init__(cor_pelo=cor_pelo, cor_bico=cor_bico, **kw)

    #gato = Gato(nro_patas=4, cor_pelo='preto')
    #print(gato.cor_pelo,gato.nro_patas)

orito = orito(nro_patas=4, cor_pelo='marrom', cor_bico='amarelo')
print(orito.cor_pelo, orito.cor_bico, orito.nro_patas)