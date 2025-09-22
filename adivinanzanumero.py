
import random


numero_secreto= random.randint(1,101)
cant_intentos = 0
cant_max_int = 6
adivinado= False

print("bienvenido")

while not adivinado and cant_intentos < cant_max_int:
    numero=int(input("Elige un número del 1 al 100:  "))

    if numero==numero_secreto:
        print("felicitaciones! Has ganado")
        adivinado=True
    elif numero < numero_secreto:
        print("el numero secreto es mayor al ingresado")
    else:
        print ("el numero secreto es menor al ingresado")
    
    cant_intentos += 1

if cant_intentos >= cant_max_int:
    print ("has alcanzado el máximo de intentos")



