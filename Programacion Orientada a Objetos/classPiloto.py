import random

class Piloto:
    def __init__(self, nombre, moto):
        self.nombre = nombre
        self.moto = moto
        self.puntos = 0

    def getNombre(self):
        return self.nombre

    def getMoto(self):
        return self.moto

    def getPuntos(self):
        return self.puntos
    
    def correr(self):
        puntos_ganados = random.randint(10, 50)
        self.puntos += puntos_ganados
        print("Terminó la carrera")
        print("Piloto", self.nombre)
        print("Puntos obtenidos", puntos_ganados)
        print("Puntos acumulados", self.puntos)

