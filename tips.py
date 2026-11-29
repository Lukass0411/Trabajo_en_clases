def suma(numero1,numero2):
    return numero1+numero2
def resta(numero1,numero2):
    return numero1-numero2
def multiplicacion(numero1,numero2):
    return numero1*numero2
def division(numero1,numero2):
    return numero1/numero2
def haga_lo_que_quiera():
    print("lo que quiera")

print("Bienvenido a la Calculadora")
print("1) Suma")
print("2) Resta")
print("3) Multiplicación")
print("4) División")
opcion = int(input("Ingrese la opcion:\n"))
primer_valor = int(input("Ingrese primer valor:\n"))
segundo_valor = int(input("Ingrese segundo valor:\n"))

match opcion:
    case 1:
        print(suma(primer_valor,segundo_valor))
    case 2:
        print(resta(primer_valor,segundo_valor))
    case 3:
        print(multiplicacion(primer_valor,segundo_valor))
    case 4:
        print(division(primer_valor,segundo_valor))

#====================================================================================

from functools import reduce
import operator

def suma(numero_lista):
    valor = sum(numero_lista)
    return valor
def resta(numero_lista):
    valor =  reduce(operator.sub, numero_lista)
    return valor
def multiplicacion(numero_lista):
    valor = 0
    return valor
def division(numero_lista):
    valor = 0
    return valor

lista_numeros = []
try:
    print("Bienvenido a la Calculadora")
    print("1) Suma")
    print("2) Resta")
    print("3) Multiplicación")
    print("4) División")

    opcion = int(input("Ingrese la opcion:\n"))
    while(opcion < 1 or opcion > 4):
        print("Opcion invalida, vuelva a ingresarla")
        opcion = int(input("Ingrese la opcion:\n"))

    cantidad_numeros = int(input("Ingrese la cantidad de numeros a ingresar:\n"))
    while(cantidad_numeros < 2):
        print("Cantidad invalida, vuelva a ingresarla")
        cantidad_numeros = int(input("Ingrese cantidad:\n"))

    for contador in range(cantidad_numeros):
        print("Iteracion: ", contador+1)
        numero_ingresado = int(input("Ingrese el numero: "))
        lista_numeros.append(numero_ingresado)

    match opcion:
        case 1:
            print(suma(lista_numeros))
        case 2:
            print(resta(lista_numeros))
        case 3:
            print(multiplicacion(lista_numeros))
        case 4:
            print(division(lista_numeros))
except:
    print("Ha ocurrido un error")

#===================================================================================================

numeros = []
while len < 10:
    try:
        numeros_ingresados =int(input("Ingrese los numeros que desea ingresar: ")) 
        numeros.append(numeros_ingresados)
    except:
        print("Error, debe ingresar solamente numeros enteros.")

opcion=0
while opcion != 3:
    print('''
    === Bienvenido al menu ===
    Como desea mostrar el programa:
    1. Mostrar de mayor a menor
    2. Mostrar de menor a mayor
    3. Salir
    ''')
    try:
        opcion = int(input("Ingrese la opcion que desea: "))
    except:
        print("Error, debe ingresar una opcion del 1 al 3.")
    if opcion == 1:
        cantidad = len(numeros)
        for pasada in range(cantidad - 1):
            for posicion in range (cantidad- 1 - pasada):
                if numeros[posicion] < numeros [posicion + 1]:
                    numeros[posicion], numeros[posicion + 1] = numeros[posicion + 1], numeros[posicion]
        print("Lista ordenada de mayor a menor: ", numeros)
    elif opcion == 2:
        cantidad = len(numeros)
        for pasada in range(cantidad - 1):
            for posicion in range (cantidad- 1 - pasada):
                if numeros[posicion] > numeros [posicion + 1]:
                        numeros[posicion], numeros[posicion + 1] = numeros[posicion + 1], numeros[posicion]
        print("Lista ordenada de mayor a menor: ", numeros)
    elif opcion == 3:
        print("Saliendo del programa.")
    else:
        print("Error, opcion no valida, intente denuevo.")
#========================================================================================================================

# Parcial 4 (Forma A)
# ---------------------------------------------------------------
# Funciones de menú
# ---------------------------------------------------------------
def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar mascota")
    print("2. Buscar mascota")
    print("3. Eliminar mascota")
    print("4. Actualizar estado")
    print("5. Mostrar mascotas")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    opcion = 0
    valida = False
    while not valida:
        try:
            opcion = int(input("Ingrese la opcion:\n"))
            if opcion < 1 or opcion > 6:
                print("Opcion invalida, vuelva a ingresarla")
            else:
                valida = True
        except ValueError:
            print("Error, debe ingresar un numero entero del 1 al 6.")
    return opcion


# ---------------------------------------------------------------
# Funciones de validacion (retornan True o False, no imprimen)
# ---------------------------------------------------------------
def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_edad(edad):
    return edad > 0


def validar_peso(peso):
    return peso > 0


# ---------------------------------------------------------------
# Funciones de las opciones
# ---------------------------------------------------------------
def agregar_mascota(lista_mascotas):
    nombre = input("Ingrese el nombre de la mascota:\n")
    if not validar_nombre(nombre):
        print("Error: el nombre no puede estar vacio.")
        return

    try:
        edad = int(input("Ingrese la edad de la mascota:\n"))
    except ValueError:
        print("Error: la edad debe ser un numero entero.")
        return
    if not validar_edad(edad):
        print("Error: la edad debe ser mayor que cero.")
        return

    try:
        peso = float(input("Ingrese el peso de la mascota (kg):\n"))
    except ValueError:
        print("Error: el peso debe ser un numero decimal.")
        return
    if not validar_peso(peso):
        print("Error: el peso debe ser mayor que cero.")
        return

    mascota = {
        "nombre": nombre,
        "edad": edad,
        "peso": peso,
        "adoptado": False
    }
    lista_mascotas.append(mascota)
    print("Mascota agregada correctamente.")


def buscar_mascota(lista_mascotas, nombre_buscado):
    for posicion in range(len(lista_mascotas)):
        if lista_mascotas[posicion]["nombre"] == nombre_buscado:
            return posicion
    return -1


def actualizar_estado(lista_mascotas):
    for mascota in lista_mascotas:
        if mascota["peso"] <= 15.0:
            mascota["adoptado"] = True
        else:
            mascota["adoptado"] = False


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
mascotas = []
opcion = 0

while opcion != 6:
    mostrar_menu()
    opcion = leer_opcion()

    if opcion == 1:
        agregar_mascota(mascotas)

    elif opcion == 2:
        nombre = input("Ingrese el nombre a buscar:\n")
        posicion = buscar_mascota(mascotas, nombre)
        if posicion != -1:
            mascota = mascotas[posicion]
            print("Mascota encontrada en la posicion:", posicion)
            print("Nombre:", mascota["nombre"])
            print("Edad:", mascota["edad"])
            print("Peso:", mascota["peso"])
            if mascota["adoptado"]:
                print("Estado: ADOPTADO")
            else:
                print("Estado: EN ADOPCION")
        else:
            print("La mascota '" + nombre + "' no se encuentra registrada.")

    elif opcion == 3:
        nombre = input("Ingrese el nombre de la mascota a eliminar:\n")
        posicion = buscar_mascota(mascotas, nombre)
        if posicion != -1:
            mascotas.pop(posicion)
            print("Mascota eliminada correctamente.")
        else:
            print("La mascota '" + nombre + "' no se encuentra registrada.")

    elif opcion == 4:
        actualizar_estado(mascotas)
        print("Estado de las mascotas actualizado.")

    elif opcion == 5:
        actualizar_estado(mascotas)
        print("\n=== LISTA DE MASCOTAS ===\n")
        for mascota in mascotas:
            print("Nombre:", mascota["nombre"])
            print("Edad:", mascota["edad"])
            print("Peso:", mascota["peso"])
            if mascota["adoptado"]:
                print("Estado: ADOPTADO")
            else:
                print("Estado: EN ADOPCION")
            print("*********************************************")

    elif opcion == 6:
        print("Gracias por usar el sistema. Vuelva Pronto")