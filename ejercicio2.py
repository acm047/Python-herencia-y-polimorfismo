class Figura:
    def area(self):
        return 0
    def perimetro(self):
        return 0
class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
    def area(self):
        return 3.1416 * (self.radio ** 2)
    def perimetro(self):
        return 2 * 3.1416 * self.radio
class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado
    def area(self):
        return self.lado ** 2
    def perimetro(self):
        return 4 * self.lado
class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def area(self):
        return self.base * self.altura
    def perimetro(self):
        return 2 * (self.base + self.altura)
figuras = [Circulo(4), Cuadrado(5), Rectangulo(6, 3)]
for f in figuras:
    print(type(f).__name__, "= area:", f.area(), "| perimetro:", f.perimetro())
    