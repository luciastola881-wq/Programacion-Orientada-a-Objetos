from classPiloto import Piloto
from Videojuegos import Videojuego

print("====================================")
print(" BIENVENIDOS AL JUEGO")
print("====================================")
print("En este juego podrás registrar pilotos,")
print("realizar carreras y conocer al ganador.")
print()

juego = Videojuego()

while True:

    print()
    print("==========================")
    print(" MENU PRINCIPAL")
    print("==========================")

    print("1. Registrar un nuevo piloto")
    print("2. Mostrar todos los pilotos")
    print("3. Iniciar una carrera")
    print("4. Mostrar el ganador")
    print("5. Consultar cantidad de pilotos")
    print("6. Salir del juego")

    print("=========================")
    opcion = int(input("Seleccione una opción: "))

    if opcion == 1:
        print()
        print("===== REGISTRO DE LOS PILOTOS =====")

        nombre = input("Ingrese el nombre del piloto: ")
        moto = input("Ingrese el modelo de la moto: ")

    if nombre == "or moto == "":
       print("error los datos no pueden estar vacios")

    elif juego.existe_piloto(nombre)):
         print("error ese piloto ya esta registrado")

    else:
        nuevo_piloto = Piloto(nombre,moto)
        juego.registrar_piloto(nuevo_piloto)

        if nombre == "" or moto == "":
            print("Error: los datos no pueden estar vacíos.")

        #ACA DEBERIA IR UN METODO DE VIDEOJEUGO PARA VER SI EL PILOTO EXISTE O NO
        for piloto in self.pilotos:
            if piloto.nombre.lower() == nombre.lower():
                print("Error: ese piloto ya está registrado.")
                return 
        #SI NO EXISTE HACE ESTO:
            nuevo_piloto = Piloto(nombre, moto)
            juego.registrar_piloto()

    elif opcion == 2:
             print()
             print("===== LISTA DE PILOTOS =====")
             juego.mostrar_pilotos()

    elif opcion == 3:
        print()
        print("===== INICIAR CARRERA =====")
        juego.iniciar_carrera()

    elif opcion == 4:
        print()
        print("===== RESULTADOS =====")
        juego.mostrar_ganador()

elif opcion == 5:
    print()
        print("===== CANTIDAD DE PILOTOS =====")
        print("Pilotos registrados:", len(juego.pilotos))

 elif opcion == 6:
      print()
      print("Gracias por participar.")
      print("¡Hasta la próxima!")
      break

else:
    print()
    print("Opción incorrecta.")
    print("Por favor, seleccione una opción del 1 al 6.")




