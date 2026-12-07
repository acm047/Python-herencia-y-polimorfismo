class Deportes:
    def __init__(self, jugadores):
        self.jugadores = jugadores

    def jugar(self):
        print("Jugando un deporte")

class Futbol(Deportes):
    def jugar(self):
        print(f"Fútbol: {self.jugadores} jugadores por equipo con balón")

class Baloncesto(Deportes):
    def jugar(self):
        print(f"Baloncesto: {self.jugadores} jugadores lanzando al aro")

class Volley_Ball(Deportes):
    def jugar(self):
        print(f"Voleibol: {self.jugadores} jugadores pasando sobre la red")

for d in [Futbol(11), Baloncesto(5), Volley_Ball(6)]:
    d.jugar()