
#EJERCICIOS 08/04/2026

# 1. En un sistema de automatización industrial, un motor puede estar encendido o apagado. Si la temperatura de la máquina supera los 80 grados, el motor debe apagarse automáticamente. Escribir un programa que controle el estado del motor y lo apague si la temperatura supera los 80 grados.
"""temperatura = float(input("Ingrese la temperatura actual: "))
estado = input("¿El motor está encendido? (SI/NO): ").upper()
if estado == "SI":
    motor_encendido = True
else:
    motor_encendido = False
if temperatura > 80 and motor_encendido:
    motor_encendido = False
    print("90Temperatura alta. El motor se ha apagado automáticamente.")
elif temperatura > 80 and not motor_encendido:
    print("Temperatura alta, pero el motor ya estaba apagado.")
else:
    print("Temperatura normal.")
if motor_encendido:
    print("Estado del motor: Encendido")
else:
    print("Estado del motor: Apagado")"""


# 2. Un programa de descarga de archivos multimedia tiene diferentes velocidades de descarga según la calidad de la conexión a internet del usuario. Si la conexión es mayor a 20 Mbps, la velocidad de descarga será de 10 Mbps, si la conexión es menor a 20 Mbps pero mayor a 5 Mbps, la velocidad será de 5 Mbps y si la conexión es menor a 5 Mbps, la velocidad de descarga será de 1 Mbps. Escribir un programa que calcule el tiempo de descarga de un archivo y el ancho de banda utilizado, según la velocidad de descarga.
"""conexion_usuario = float(input("¿Cuál es la velocidad de su conexión (Mbps)?: "))
tamano_archivo = float(input("¿De qué tamaño es el archivo (Mb)?: "))
if conexion_usuario > 20:
    ancho_banda_utilizado = 10
elif conexion_usuario > 5:
    ancho_banda_utilizado = 5
else:
    ancho_banda_utilizado = 1
tiempo_descarga = tamano_archivo / ancho_banda_utilizado
print("--- RESULTADOS ---")
print(f"Ancho de banda utilizado: {ancho_banda_utilizado} Mbps")
print(f"Tiempo estimado de descarga: {tiempo_descarga} segundos")"""


# 3. Una universidad ofrece un descuento a los estudiantes que depende del estrato y la edad. Si el estrato es 1 y su edad es menor a 18 el descuento será del 20% sobre el valor de la matrícula. Si el estrato es 1 y el alumno tiene 18 o mas años, el descuento será del 15%. Si el estrato es 2 y la edad es menor a 18 años, el descuento será del 10% y si el estrato es 2 y la edad es 18 años o mas, el descuento será del 5%.
#Escribir el precio que deberá pagar un estudiante por su matrícula y el valor del descuento.
"""estrato = int(input("Ingrese su estrato (1 o 2): "))
edad = int(input("Ingrese su edad: "))
matricula = float(input("Ingrese el valor de la matrícula: "))
if estrato == 1:
    if edad < 18:
        descuento = 0.20
    else:
        descuento = 0.15
elif estrato == 2:
    if edad < 18:
        descuento = 0.10
    else:
        descuento = 0.05
else:
    descuento = 0
    print("Estrato no válido")
valor_descuento = matricula * descuento
valor_final = matricula - valor_descuento
print("Descuento aplicado:", descuento * 100, "%")
print("Valor del descuento:", valor_descuento)
print("Valor a pagar:", valor_final)"""


#4. Tomando como base los resultados obtenidos en un laboratorio de análisis clínicos, un médico determina si una persona tiene anemia o no, lo cual depende de su nivel de hemoglobina en la sangre, de su edad y de su sexo.
#Si el nivel de hemoglobina que tiene una persona es menor que el rango que le corresponde, se determina su resultado como positivo y en caso contrario como negativo.
#La tabla en la que el medico se basa para obtener el resultado es la siguiente:
"""edad = float(input("Ingrese la edad (en años, puede usar decimales): "))
sexo = input("Ingrese su sexo (hombre/mujer): ").lower()
hemoglobina = float(input("Ingrese su nivel de hemoglobina: "))
if edad >= 0 and edad <= (1/12):  
    min_h = 13
    max_h = 26
elif edad > (1/12) and edad <= 0.5:  
    min_h = 10
    max_h = 18

elif edad > 0.5 and edad <= 1:
    min_h = 11
    max_h = 15
elif edad > 1 and edad <= 5:
    min_h = 11.5
    max_h = 15
elif edad > 5 and edad <= 10:
    min_h = 12.6
    max_h = 15.5
elif edad > 10 and edad <= 15:
    min_h = 13
    max_h = 15.5
else:  
    if sexo == "mujer":
        min_h = 12
        max_h = 16
    else:
        min_h = 14
        max_h = 18
if hemoglobina < min_h:
    print("Resultado: POSITIVO (Anemia)")
else:
    print("Resultado: NEGATIVO")
print(f"Rango normal: {min_h} - {max_h} g%")"""


# 5. En un sistema de control de calidad, se deben inspeccionar las piezas de un producto para determinar si cumplen con los estándares de calidad. Si la pieza es defectuosa, se debe marcar como rechazada y enviar una alerta al operador. Si la pieza cumple con los estándares de calidad, se debe marcar como aprobada y continuar con la producción.  Realice un programa que lea una entrada binaria en la que los 1s significan estándares de calidad cumplidos y los 0s significan estándares de calidad No cumplidos.  El programa debe rechazar la pieza ante cualquier estándar no cumplido.
"""cadena = input("Ingrese los resultados (solo 1 y 0): ")
if "0" in cadena:
    print("Pieza RECHAZADA")
    print("Alerta: se encontró un estándar no cumplido")
else:
    print("Pieza APROBADA")
    print("Continúa en producción")"""








#EJERCICIOS 13/04/2026


# 1. Leer una serie de números por parte del usuario hasta que el número ingresado sea negativo y determinar:
# *   Sumatoria de los números leídos
# *   Cantidad de números pares e impares
# *   El número menor y mayor leído


# sum = 0
# par = 0
# inpar = 0
# mayor = None
# menor = None


# while True:
#     num = int(input("Ingrese el numero: "))
#     if num < 0:
#         print("pon numeros positivos")
#         break
#     else:
#         sum += num
#         if num %2 ==0:
#             par += 1
#         else:
#             inpar += 1
#             if mayor is None or num > mayor:
#                 mayor = num
#             if menor is None or num < menor:
#                 menor = num


# print("\n--- RESULTADOS FINALES ---")
# print("La sumatoria de los números es:", sum)
# print("Cantidad de pares:", par)
# print("Cantidad de impares:", inpar)
# print("El número mayor es:", mayor)
# print("El número menor es:", menor)


# 2.EJERCICIO
                
# 2. Leer un número y presentar la tabla de multiplicar de ese número entre 1 y 10.  Utilizar el siguiente formato de ejemplo:

# 1 x 1 = 1
# 1 x 2 = 2
# 1 x 3 = 3
# 1 x 4 = 4
# 1 x 5 = 5

# resultado = 0
# num = int(input("INGRESE EL NUMERO: "))

# for multi in range(1, 11):
#     resultado = num * multi
#     print(f"{num} x {multi} =", resultado)


# En un partido de fútbol, se ofrece un descuento a los aficionados que depende del estrato y la edad.  
# Si el estrato es 1 y su edad es menor a 18 el descuento será del 20% sobre el valor de la boleta.  
# Si el estrato es 1 y el alumno tiene 18 o mas años, el descuento será del 15%. 
# Si  el estrato es 2 y la edad es menor a 18 años, el descuento será del 10% 
# y si el estrato es 2 y la edad es 18 años o más, el descuento será del 5%.
# Determinar el total del dinero recaudado y descontado por las últimas N personas que ingresan al partido.


# 3. En un partido de fútbol, se ofrece un descuento a los aficionados que depende del estrato y la edad.  
# Si el estrato es 1 y su edad es menor a 18 el descuento será del 20% sobre el valor de la boleta.   
# Si el estrato es 1 y el alumno tiene 18 o mas años, el descuento será del 15%. 
# Si  el estrato es 2 y la edad es menor a 18 años, el descuento será del 10% y si el estrato es 2 y la edad es 18 años o más, el descuento será del 5%.  
# Determinar el total del dinero recaudado y descontado por las últimas N personas que ingresan al partido.

"""valor_boleta = 20000
Descuento = 0
total_descontado = 0
total_acumulado = 0
pago_final = 0
estrato = int(input("Ingrese su estrato: "))
edad = int(input("Ingrese su edad: "))


if estrato == 1 and edad <18:
    Descuento= valor_boleta * .20
    pago_final = (valor_boleta - Descuento)
elif estrato ==1 and edad >=18:
    Descuento=valor_boleta * .15
    pago_final = (valor_boleta - Descuento)
elif estrato ==2 and edad <18:
    Descuento=valor_boleta * .10
    pago_final = (valor_boleta - Descuento)
elif estrato ==2 and edad >= 18:
    Descuento=valor_boleta * .05
    pago_final = (valor_boleta - Descuento)
total_descontado += Descuento
total_acumulado += pago_final

print(f"el descuento es de: {Descuento}")
print(f"el total a pagar es de: {total_acumulado}")"""


"""lenguajes = ["python","java","PHP"]
print (lenguajes) #imprime la lista completa
print (lenguajes[0]) #imprime el valor de la poscion del valor 0
lenguajes [0] = "python 3" #da um muevo valor al elemento de la posicion 0
print (lenguajes)

numeros = [3,4,6,2,6,8,4,9]
res = numeros [-3] + numeros [5]
print


mi_lista = list("1234567")
print (type(mi_lista))
print (mi_lista)

mi_lista = list(range(1,11))
print (type(mi_lista))
print (mi_lista)
print (mi_lista[3])"""

#4. Realice un juego que simule el lanzamiento de un dado (muestre un valor aleatorio entre 1 y 6) el programa debe llevar la cuenta del total de lanzamientos.  Si el jugador lanza 10 veces sin sacar 1 gana el juego, en caso de sacar el 1 antes de los 10 lanzamientos pierde.
#Nota: si ya lanzó 10 veces sin sacar el 1 y ganó, no se le debe dejar volver a lanzar

"""def lanzar_dado():
    from random import randint
    return randint(1, 6)

total_lanzamientos = 0
while total_lanzamientos < 10:
    input("Presione Enter para lanzar el dado...")
    resultado = lanzar_dado()
    total_lanzamientos += 1
    print(f"Lanzamiento {total_lanzamientos}: Obtuviste un {resultado}")
    
    if resultado == 1:
        print("¡Perdiste! Sacaste un 1.")
        break
else:    print("¡Ganaste! Lanzaste 10 veces sin sacar un 1.")"""


#5. Leer un password de ingreso a un programa y mostrar el mensaje de bienvenida si es correcto. Mientras no lo sea, debe mostrar el mensaje de Password incorrecto. El programa debe terminar automáticamente al quinto intento fallido.

"""def verificar_password(password):
    password_correcto = "secreto123"
    return password == password_correcto

intentos = 0 
while intentos < 5:
    password_ingresado = input("Ingrese el password: ")
    if verificar_password(password_ingresado):
        print("¡Bienvenido!")
        break
    else:
        intentos += 1
        print("Password incorrecto.")
if intentos == 5:
    print("Has alcanzado el número máximo de intentos. El programa se cerrará.")"""





#EJERCICIOS 20/04/2026

#1. Pregunte al usuario cuántos elementos desea ingresar en una lista, luego solicite cada uno de ellos y presente el contenido de la lista y su contenido invertido.
"""num_elementos = int(input("¿Cuántos elementos desea ingresar en la lista?: "))
mi_lista = []
for i in range(num_elementos):
    elemento = input(f"Ingrese el elemento {i+1}: ")
    mi_lista.append(elemento)
print("Contenido de la lista:", mi_lista)
lista_invertida = mi_lista[::-1]
print("Contenido invertido de la lista:", lista_invertida)"""



#2. Solicite al usuario dos frases y devuelva una lista con todas las letras que se repiten en la misma posición de ambas frases
"""frase1 = input("Ingrese la primera frase: ")
frase2 = input("Ingrese la segunda frase: ")
letras_repetidas = []

for i in range(min(len(frase1), len(frase2))):
    if frase1[i] == frase2[i]:
        letras_repetidas.append(frase1[i])

print("Letras que se repiten en la misma posición:", letras_repetidas)"""



#3. Cree una aplicación que presente un menú con las siguientes opciones:
#Aplicaciones con Listas

#1. Ingresar lista nueva
#2. Ordenar lista
#3. Promedio lista
#4. Buscar elemento
#5. Salir

#*Ingresar lista* solicita los elementos de una lista, terminando con el ingreso de un número negativo el cual no formará parte de la lista
#*Ordenar lista* Presenta los valores de la lista ordenados.
#*Promedio lista* Muestra el promedio de los valores de la lista
#*Buscar elemento* solicita un número a buscar en la lista e indica si se encuentra en ella y cuántas veces aparece.
#*Salir* Termina la ejecución del programa

"""mi_lista = []
while True:
    print("--- MENÚ ---")
    print("1. Ingresar lista nueva")
    print("2. Ordenar lista")
    print("3. Promedio lista")
    print("4. Buscar elemento")
    print("5. Salir")
    
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        mi_lista = []
        while True:
            num = int(input("Ingrese un número (negativo para terminar): "))
            if num < 0:
                break
            mi_lista.append(num)
        print("Lista ingresada:", mi_lista)
    
    elif opcion == "2":
        if mi_lista:
            lista_ordenada = sorted(mi_lista)
            print("Lista ordenada:", lista_ordenada)
        else:
            print("La lista está vacía.")
    
    elif opcion == "3":
        if mi_lista:
            promedio = sum(mi_lista) / len(mi_lista)
            print("Promedio de la lista:", promedio)
        else:
            print("La lista está vacía.")
    
    elif opcion == "4":
        if mi_lista:
            elemento = int(input("Ingrese el número a buscar: "))
            cantidad = mi_lista.count(elemento)
            if cantidad > 0:
                print(f"El número {elemento} se encuentra en la lista y aparece {cantidad} veces.")
            else:
                print(f"El número {elemento} no se encuentra en la lista.")
        else:
            print("La lista está vacía.")
    
    elif opcion == "5":
        print("Saliendo del programa...")
        break
    
    else:
        print("Opción no válida. Por favor, seleccione una opción del menú.")"""



#4. Leer una frase y almacenar en una tupla la frase leída pero sin espacios.  Mostrar el contenido de la tupla.

"""frase = input("Ingrese una frase: ")
tupla_sin_espacios = tuple(frase.replace(" ", ""))
print("Contenido de la tupla sin espacios:", tupla_sin_espacios)"""





#EJERCICIOS 22/04/2026

#1. Leer una frase y devolver el conjunto de caracteres diferentes que se encuentran presentes en la frase leída

"""frase = input("Ingrese una frase: ")
conjunto_caracteres = set(frase)
print("Conjunto de caracteres diferentes en la frase:", conjunto_caracteres)"""


#2. En una escuela se permite la inscripción de sus alumnos a las siguientes actividades deportivas: futbol (f), baloncesto (b).
#Realice un programa que permita ingresar el nombre de sus estudiantes e inscribir a cada uno en uno o los dos deportes.

#La aplicación debe mostrar los siguientes listados:
#  * Estudiantes inscritos en fulbol
#  * Estudiantes inscritos en baloncesto
#  * Estudiantes inscritos en ambos deportes
#  * Todos los estudiantes inscritos en algún deporte
#  * Estudiantes inscritos en solo un deporte.

"""futbol = set()
baloncesto = set()

while True:
    nombre = input("Ingrese el nombre del estudiante (o 'salir' para terminar): ")
    if nombre.lower() == 'salir':
        break
    deporte = input("¿A qué deporte desea inscribirse? (f para futbol, b para baloncesto, ambos para ambos deportes): ").lower()
    
    if deporte == 'f':
        futbol.add(nombre)
    elif deporte == 'b':
        baloncesto.add(nombre)
    elif deporte == 'ambos':
        futbol.add(nombre)
        baloncesto.add(nombre)
    else:
        print("Opción no válida. Por favor, ingrese 'f', 'b' o 'ambos'.")

print("--- LISTADOS ---")
print("Estudiantes inscritos en futbol:", futbol)
print("Estudiantes inscritos en baloncesto:", baloncesto)
print("Estudiantes inscritos en ambos deportes:", futbol & baloncesto)
print("Todos los estudiantes inscritos en algún deporte:", futbol | baloncesto)
print("Estudiantes inscritos en solo un deporte:", (futbol | baloncesto) - (futbol & baloncesto))"""


#3. Realice un programa traductor de frutas del español al inglés.  Para ello, solicite el nombre de una fruta al usuario y muestre su traducción al inglés. 
# Si la fruta no se encuentra en el diccionario, permítale al usuario agregarla con su respectiva traducción.  
# El programa solo termina cuando el usuario ingresa una fruta que no está en el diccionario y no desea agregarla.

"""frutas = {"manzana": "apple", "banana": "banana", "naranja": "orange"}
while True:
    fruta = input("Ingrese el nombre de una fruta en español (o 'salir' para terminar): ").lower()
    if fruta == 'salir':
        print("Saliendo del programa...")
        break
    elif fruta in frutas:
        print(f"La traducción de '{fruta}' al inglés es: {frutas[fruta]}")
    else:
        agregar = input(f"La fruta '{fruta}' no está en el diccionario. ¿Desea agregarla? (s/n): ").lower()
        if agregar == 's':
            traduccion = input(f"Ingrese la traducción de '{fruta}' al inglés: ")
            frutas[fruta] = traduccion
            print(f"Fruta '{fruta}' agregada con la traducción '{traduccion}'.")
        else:
            print("Fruta no agregada. Intente con otra fruta.")"""


#4. Se requiere almacenar la siguiente información de los 5 estudiantes de un grupo:
#*id, nombre, edad, nota*

#Posteriormente:
#* (a) Mostrar toda la información de todos los estudiantes
#* (b) solicitar el id de un estudiante para mostrar su respectiva información.

"""estudiantes = {
    1: {"nombre": "Juan", "edad": 20, "nota": 3.5},
    2: {"nombre": "María", "edad": 22, "nota": 4.0},
    3: {"nombre": "Pedro", "edad": 19, "nota": 3.8},
    4: {"nombre": "Ana", "edad": 21, "nota": 4.2},
    5: {"nombre": "Luis", "edad": 23, "nota": 3.9}
}
print("--- INFORMACIÓN DE TODOS LOS ESTUDIANTES ---")
for id_estudiante, info in estudiantes.items():
    print(f"ID: {id_estudiante}, Nombre: {info['nombre']}, Edad: {info['edad']}, Nota: {info['nota']}")

while True:
    id_buscar = int(input("Ingrese el ID del estudiante para mostrar su información (o 0 para salir): "))
    if id_buscar == 0:
        print("Saliendo del programa...")
        break
    elif id_buscar in estudiantes:
        info = estudiantes[id_buscar]
        print(f"ID: {id_buscar}, Nombre: {info['nombre']}, Edad: {info['edad']}, Nota: {info['nota']}")
    else:
        print("ID no encontrado. Por favor, ingrese un ID válido.")""" 




#EJERCICIOS 29/04/2026

#1. Realiza una función que tome una lista de números enteros y devuelva dos listas ordenadas. La primera con los números pares y la segunda con los números impares.

"""def separar_pares_impares(lista):
    pares = []
    impares = []
    for num in lista:
        if num % 2 == 0:
            pares.append(num)
        else:
            impares.append(num)
    return sorted(pares), sorted(impares)
numeros = [5, 2, 9, 1, 4, 6, 3, 8, 7]
pares, impares = separar_pares_impares(numeros)
print("Números pares ordenados:", pares)
print("Números impares ordenados:", impares)"""


#2. Realiza una función que reciba una palabra y devuelva un diccionario donde las claves sean las diferentes letras que se encuentran en la palabra y los valores sean el número de veces que se repite cada letra en la palabra
#Ejemplo: servicio
#{"s": 1, "e":1,"r":1,     "i":2}

"""def contar_letras(palabra):
    conteo = {}
    for letra in palabra:
        conteo[letra] = conteo.get(letra, 0) + 1
    return conteo

palabra = input("Ingrese una palabra: ")
print("Conteo de letras:", contar_letras(palabra))"""


#3. Realiza una función recursiva que reciba un número y muestre los números pares entre 1 y el número leído.

"""def mostrar_pares(num):
    if num < 2:
        return
    if num % 2 == 0:
        print(num)
    mostrar_pares(num - 1)

numero = int(input("Ingrese un número: "))
print(f"Números pares entre 1 y {numero}:")
mostrar_pares(numero)"""


#4. Realiza una función que reciba un número y devuelva una cadena con los nombres de los números recibidos, separando cada número con un guión medio.  Por ejemplo, si el número recibido es 134, la función devolverá la cadena "uno - tres - cuatro"

"""def numero_a_palabra(num):
    numeros_palabras = {
        '0': 'cero',
        '1': 'uno',
        '2': 'dos',
        '3': 'tres',
        '4': 'cuatro',
        '5': 'cinco',
        '6': 'seis',
        '7': 'siete',
        '8': 'ocho',
        '9': 'nueve'
    }
    resultado = []
    for digito in str(num):
        resultado.append(numeros_palabras.get(digito, ""))
    return " - ".join(resultado)
numero = int(input("Ingrese un número: "))
print(f"El número {numero} en palabras es: {numero_a_palabra(numero)}")"""


#5. Finaliza el siguiente código con una gestión completa de sus excepciones.  El objetivo del programa es solicitar al usuario una posición de una lista y devolver el valor que se encuentra en dicha posición.  Prueba el programa enviando una posición inexistente y enviando una letra como posición.  El programa sólo terminará cuando se ejecute correctamente
#lista = [3,5,6,8]
#pos = int(input("ingrese la posición del elemento que desea obtener:"))
#print(f"El valor en la posicion {pos} es {lista[pos]}")

"""lista = [3, 5, 6, 8]
while True:
    try:
        pos = int(input("ingrese la posición del elemento que desea obtener: "))
        print(f"El valor en la posicion {pos} es {lista[pos]}")
        break
    except IndexError:
        print("La posición ingresada no existe en la lista.")
    except ValueError:
        print("Por favor, ingrese un número válido.")
    except Exception as e:
        print("Ocurrió un error:", e)"""


#6. Realiza una función llamada agregar_una_vez(lista, el) que reciba una lista y un elemento. La función debe añadir el elemento al final de la lista con la condición de no repetir ningún elemento. Además si este elemento ya se encuentra en la lista se debe invocar un error de tipo ValueError que debes capturar y mostrar este mensaje en su lugar:

#Error: Imposible añadir elementos duplicados => [elemento].

#Mostrar el siguiente mensaje siempre que se ejecute independientemente de que la ejecución haya sido exitosa o no
#```
#Gracias por usar este programa

"""def agregar_una_vez(lista, el):
    if el in lista:
        raise ValueError(f"Error: Imposible añadir elementos duplicados => {el}.")
    else:
        lista.append(el)
        print(f"Elemento '{el}' añadido a la lista.")
    finally:
        print("Gracias por usar este programa.")
mi_lista = [1, 2, 3]
agregar_una_vez(mi_lista, 4)  # Añade el elemento 4 a la lista
agregar_una_vez(mi_lista, 2)  # Intenta añadir el elemento
agregar_una_vez(mi_lista, 5)  # Añade el elemento 5 a la lista
agregar_una_vez(mi_lista, 3)  # Intenta añadir el elemento 3 a la lista
print("Lista final:", mi_lista)"""