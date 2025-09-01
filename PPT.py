nombre1 = input("Nombre jugador 1 ")
nombre2 = input("Nombre jugador 2 ")

jugador1 = input("jugador1, Piedra, papel o tijeras?: ")
jugador2 = input("jugador2, Piedra, papel o tijeras?: ")

condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
condicion2 = jugador1 == "papel" and jugador2 == "piedra"
condicion3 = jugador1 == "tijera" and jugador2 == "papel"

if jugador1 == jugador2:
    print("Empate!")
elif condicion1 or condicion2 or condicion3:
    print("Ganaste", nombre1)
else:
    print("Ganaste", nombre2)
