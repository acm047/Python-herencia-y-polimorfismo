class Cuadrilatero:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def CalculaArea(self):
        return self.base * self.altura
class Cuadrado(Cuadrilatero):
    def __init__(self, lado):
        super().__init__(lado, lado)
class Rectangulo(Cuadrilatero):
    pass
class Trapezoide(Cuadrilatero):
    def __init__(self, base_mayor, base_menor, altura):
        super().__init__(base_mayor, altura)
        self.base_menor = base_menor
    def CalculaArea(self):
        return ((self.base + self.base_menor) * self.altura) / 2
for fig in [Cuadrado(4), Rectangulo(6, 3), Trapezoide(8, 4, 5)]:
    print(type(fig).__name__, "Área:", fig.CalculaArea())