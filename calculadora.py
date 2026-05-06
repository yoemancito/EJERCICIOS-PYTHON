def sumar(*args):
    try:
        return sum(args)
    except TypeError:
        print("Error: Todos los argumentos deben ser números.")
        return None


def restar(num1, num2):
    try:
        return num1 - num2
    except TypeError:
        print("Error: Ambos argumentos deben ser números.")
        return None


def multiplicar(*args):
    try:
        resultado = 1
        for num in args:
            resultado *= num
        return resultado
    except TypeError:
        print("Error: Todos los argumentos deben ser números.")
        return None


def dividir(num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        print("Error: No es posible dividir por cero.")
        return None
    except TypeError:
        print("Error: Ambos argumentos deben ser números.")
        return None


def operacion(num1, oper, num2):
    try:
        if oper == "+":
            return sumar(num1, num2)
        elif oper == "-":
            return restar(num1, num2)
        elif oper == "*":
            return multiplicar(num1, num2)
        elif oper == "/":
            return dividir(num1, num2)
        else:
            print("Error: Operador no válido.")
            return None
    except TypeError:
        print("Error: Ambos argumentos deben ser números.")
        return None