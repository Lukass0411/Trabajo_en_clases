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