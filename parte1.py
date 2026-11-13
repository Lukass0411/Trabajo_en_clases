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

