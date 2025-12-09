import random

movimientos = ["piedra", "papel", "tijeras"] 
movimientos_ia = random.choice(movimientos)

movimiento_usuario = input("Elige tu movimiento (piedra, papel, tijeras): ").lower()
if movimiento_usuario not in movimientos:
    print("Movimiento no valido")
    quit()
print(f"Elegiste: {movimiento_usuario}")
print("La IA esta eligiendo su movimiento...")


puntos_usuario = 0
puntos_ia = 0

while puntos_usuario < 3 and puntos_ia < 3:
    movimientos_ia = random.choice(movimientos)
    print("La IA esta eligiendo su movimiento...")
    # Si el usuario elije piedra
    if movimiento_usuario.lower() == "piedra":
        if movimientos_ia == "piedra":
            print("Empate")
        elif movimientos_ia == "papel":
            print("Has perdido")
            puntos_ia += 1
        else:
            print("¡Has ganado!")
            puntos_usuario += 1
        
    # Si el usuario elije papel     
    elif movimiento_usuario.lower() == "papel":
        if movimientos_ia == "piedra":  
            print("¡Has ganado!")  
            puntos_usuario += 1                     
        elif movimientos_ia == "papel":
            print("Empate")
        else:
            print("Has perdido")
            puntos_ia += 1

    # Si el usuario elije tijeras
    elif movimiento_usuario.lower() == "tijeras":
        if movimientos_ia == "piedra":
            print("Has perdido")
            puntos_ia += 1
        elif movimientos_ia == "papel":
            print("¡Has ganado!")
            puntos_usuario += 1
        else:
            print("Empate")

    print(f"La IA eligio: {movimientos_ia}") # Movimiento que eligio la IA
    print(f"Puntuación -> Tú: {puntos_usuario} IA: {puntos_ia}")

    if puntos_usuario >= 3 or puntos_ia >= 3:
        break

    movimiento_usuario = input("Elige tu movimiento (piedra, papel, tijeras): ").lower()
    if movimiento_usuario not in movimientos:
        print("Movimiento no valido")
        break


