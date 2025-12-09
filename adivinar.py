import random

MINIMO = 1

dificultad = input("Elige una dificultad (facil, medio, dificil): ").lower()

if dificultad == "facil":
    MINIMO = 1
    MAXIMO = 10 
elif dificultad == "medio":
    MINIMO = 1
    MAXIMO = 50
elif dificultad == "dificil":
    MINIMO = 1
    MAXIMO = 100    
else:
    print("Dificultad no valida, se seleccionara 'facil' por defecto.") 



numero_azar = random.randint(MINIMO, MAXIMO)
INTENTOS = 0

while True:
    intento_usuario = int(input(f"Adivina el numero entre [{MINIMO}-{MAXIMO}] : "))
    INTENTOS += 1
    if intento_usuario > numero_azar:
        print(f"El numero es mas pequeño que {intento_usuario}. Intenta de nuevo.")
    elif intento_usuario < numero_azar:
        print(f"El numero es mas grande que {intento_usuario} . Intenta de nuevo.")
    else:
        break

print("¡Felicidades has acertado! El numero era " + str(numero_azar))
print(f"Lo has logrado en {INTENTOS} intentos.")