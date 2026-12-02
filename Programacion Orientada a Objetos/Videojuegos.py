from classPiloto import Piloto
from Videojuegos import*

class Videojuego:

    def __init__(self):
        self.pilotos = []

    def registrar_piloto(self):

        nombre = input("Ingrese el nombre del piloto: ")
        moto = input("Ingrese el modelo de la moto: ")

        if nombre == "" or moto == "":
            print("Error: los datos no pueden estar vacíos.")
            return

        for piloto in self.pilotos:

            if piloto.nombre.lower() == nombre.lower():
                print("Error: ese piloto ya está registrado.")
                return

        nuevo_piloto = Piloto(nombre, moto)

        self.pilotos.append(nuevo_piloto)

        print("Piloto registrado correctamente.")

    def mostrar_pilotos(self):

        if len(self.pilotos) == 0:
            print("No hay pilotos registrados.")
            return

        for piloto in self.pilotos:

            print("Nombre:", piloto.nombre)
            print("Moto:", piloto.moto)
            print("Puntos:", piloto.puntos)
            print("--------------------")

    def iniciar_carrera(self):

        if len(self.pilotos) == 0:
            print("No hay pilotos para competir.")
            return

        self.mostrar_pilotos()

        try:
            numero = int(input("Elija el número del piloto: "))

            if numero < 1 or numero > len(self.pilotos):
                print("Error: número de piloto inválido.")
                return

            piloto = self.pilotos[numero - 1]

            piloto.correr()
    
        except ValueError:
            print("Error: debe ingresar un número válido.")

    def existe_piloto(self,nombre):
        for piloto in self.pilotos:
            if piloto.nombre.lower()==nombre.lower():
                return True
        return False
        
    def mostrar_ganador(self):
        if len(self.pilotos) == 0:
            print("Todavía no hay pilotos registrados.")
            return

        if all(p.puntos == 0 for p in self.pilotos):
            print("Todavía no se realizaron carreras.")
            return

        ganador = max(self.pilotos, key=lambda p: p.puntos)

        print("El piloto con más puntos es:", ganador.nombre)
        print("Total de puntos:", ganador.puntos)

