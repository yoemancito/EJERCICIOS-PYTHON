import calculadora

while True:
    print("\n--- MENÚ ---")
    print("1. Sumar")
    print("2. Restar")
    print("3. Multiplicar")
    print("4. Dividir")
    print("5. Operación")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        numeros = input("Ingrese números separados por espacios: ")
        numeros = list(map(float, numeros.split()))
        resultado = calculadora.sumar(*numeros)
        print("Resultado:", resultado)

    elif opcion == "2":
        num1 = float(input("Número 1: "))
        num2 = float(input("Número 2: "))
        print("Resultado:", calculadora.restar(num1, num2))

    elif opcion == "3":
        numeros = input("Ingrese números separados por espacios: ")
        numeros = list(map(float, numeros.split()))
        print("Resultado:", calculadora.multiplicar(*numeros))    
        

    elif opcion == "4":
        num1 = float(input("Número 1: "))
        num2 = float(input("Número 2: "))
        print("Resultado:", calculadora.dividir(num1, num2))

    elif opcion == "5":
        num1 = float(input("Número 1: "))
        oper = input("Operador (+, -, *, /): ")
        num2 = float(input("Número 2: "))
        print("Resultado:", calculadora.operacion(num1, oper, num2))

    elif opcion == "6":
        print("Saliendo...")
        break

    else:
        print("Opción no válida")

    try:
        input("Presione Enter para continuar...")
    except EOFError:
        pass

