"""
1 - Nos pida un numero
2 - Nos pida otro numero
3 - Nos pida la operacion a realizar (suma, resta, multiplicacion, division)
4 - Nos muestre el resultado de la operacion
5 - Nos pregunte si queremos hacer otra operacion
6 - Si queremos hacer otra operacion, repetir desde el paso 1
7 - Si no queremos hacer otra operacion, finalizar el programa

"""
def calculadora():
    while True:
        try:
            num1 = float(input("Ingresa el primer numero: "))
            num2 = float(input("Ingresa el segundo numero: "))
            operacion = input("Ingresa la operacion a realizar (suma, resta, multiplicacion, division): ").lower()

            if operacion == "suma":
                resultado = num1 + num2
            elif operacion == "resta":
                resultado = num1 - num2
            elif operacion == "multiplicacion":
                resultado = num1 * num2
            elif operacion == "division":
                if num2 == 0:
                    print("Error: No se puede dividir entre cero.")
                    continue
                resultado = num1 / num2
            else:
                print("Operacion no valida. Intenta de nuevo.")
                continue

            print(f"El resultado de la {operacion} es: {resultado}")

            otra_operacion = input("¿Quieres hacer otra operacion? (si/no): ").lower()
            if otra_operacion != "si":
                print("Gracias por usar la calculadora. ¡Hasta luego!")
                break
        except ValueError:
            print("Entrada no valida. Por favor, ingresa numeros validos.")
calculadora()
