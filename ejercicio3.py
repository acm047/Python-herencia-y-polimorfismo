class Animal:
    def respirar(self):
        print("Respirando")
class Mamifero(Animal):
    def amamantar(self):
        print("Es mamifero")
class Canino(Mamifero):
    def aullar(self):
        print("Es canino")
class Perro(Canino):
    def ladrar(self):
        print("Guau guau")
p = Perro()
p.respirar()
p.amamantar()
p.aullar()
p.ladrar()