PI = 3.1416
class Circulo:
    def __init__(self, radio=0.0):
        self.radio = float(radio)
    def LeerRadio(self, radio):
        self.radio = float(radio)
    def Circunferencia(self):
        return 2 * PI * self.radio
    def Area(self):
        return PI * (self.radio ** 2)
class Cilindro(Circulo):
    def __init__(self, radio, altura):
        super().__init__(radio)
        self.altura = float(altura)
    def Area(self):
        return (2 * PI * self.radio * self.altura) + (2 * super().Area())
    def Volumen(self):
        return super().Area() * self.altura
class CilindroHueco(Cilindro):
    def __init__(self, radio, altura, radio_interno):
        super().__init__(radio, altura)
        self.radio_interno = float(radio_interno)
    def Area(self):
        r, ri, h = self.radio, self.radio_interno, self.altura
        return (2 * PI * (r ** 2 - ri ** 2)) + (2 * PI * r * h) + (2 * PI * ri * h)
    def Volumen(self):
        return PI * ((self.radio ** 2) - (self.radio_interno ** 2)) * self.altura

# Prueba 
circulo = Circulo(5) 
cilindro = Cilindro(5, 10)
cilindro_hueco = CilindroHueco(5, 10, 2)
print("Circulo = Longitud:", circulo.Circunferencia(), "| Area:", circulo.Area())
print("Cilindro =Area:", cilindro.Area(), "| Volumen:", cilindro.Volumen())
print("Cilindro hueco = Area:", cilindro_hueco.Area(), "| Volumen:", cilindro_hueco.Volumen())