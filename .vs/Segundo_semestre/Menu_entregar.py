import os #Para manejar lo de pausas del menu

######CONTROL DE FUNCIONES EN GENERAL

#Funcion para saber si un numero es primo
def es_primo(valor):
    valor=int(valor)
    c=1
    div=0
    while c<=valor:
        if valor % c == 0:
            div+=1
        c+=1
    if div==2:
        return True
    else:
        return False


#Funcion para saber si un numero es fibonacci
def fibonaccis(valor):
    a=0
    b=1
    t=0
    while t<int(valor):
        t=a+b
        a=b
        b=t

    if int(valor)==t:
        return True
    else:
        return False 

#Funcion para leer una lista desde el teclado
###En varias funciones existira el while y el try, esto para posibles fallos del programa
def leer_lista():
    while True:
        try:
            lista=[]
            cantidad_datos=int(input("Cantidad de datos en el la lista: "))
            for i in range(cantidad_datos):
                lista.append(int(input(f'Dato({i})=')))
            print("lista generada segun los anteriores datos: ",lista)
            return lista   
            break   
        except ValueError:
            print("Has digitado algun caracter erroneo, por favor intentalo de nuevo")        


#Funcion para leer una matriz desde el teclado
def leer_matriz():
    while True:
        try:
            matriz=[]
            filas=int(input("Cantidad de filas: "))
            columnas=int(input("Cantidad de columnas: "))
            for i in range(filas):
                fila=[]
                for j in range(columnas):
                    fila.append(int(input(f'Dato({i},{j})= ')))
                matriz.append(fila)

            print("Matriz generada segun los anteriores datos: ")
            for fila in matriz:
                print(fila)
            return matriz 
            break  
        except ValueError:
            print("Has digitado algun caracter erroneo, por favor intentalo de nuevo")     

#Funcion para llenar un conjunto desde el teclado
def llenar_conjunto_desde_teclado():
    while True:
        try:
            mi_conjunto = set()  # Crea un conjunto vacío
            while True:
                entrada = input("Ingrese un elemento (o presione Enter para finalizar): ")
                # Comprueba si el usuario presionó Enter para finalizar la entrada
                if not entrada:
                    break
                
                # Agrega el elemento al conjunto
                mi_conjunto.add(entrada)
            print("Conjunto resultante:", mi_conjunto)
            return mi_conjunto
            break
        except ValueError:
            print("Has digitado algun caracter erroneo, por favor intentalo de nuevo") 

#Funcion para determinar el factorial de un numero
def factorial(valor):
    c=int(valor)
    factorial=1
    while c>0:
        factorial*=c
        c-=1
    return factorial

#Funciones para saber que tipo de triangulo es un triangulo dado
def triangulo_equilatero(lado_1, lado_2, lado_3):
    return lado_1 == lado_2 == lado_3

def triangulo_isosceles(lado_1, lado_2, lado_3):
    return lado_1 == lado_2 or lado_1 == lado_3 or lado_2 == lado_3

def triangulo_escaleno(lado_1, lado_2, lado_3):
    return lado_1 != lado_2 and lado_1 != lado_3 and lado_2 != lado_3

def formar_diccionario_listas(lc,lv):
    diccionario_1={}
    for i in range(len(lc)):
        diccionario_1[lc[i]]=lv[i]
    return diccionario_1 


#Funcion para formar un diccionario a partir de dos listas
def formar_diccionario_listas_posibles_claves_repetidas(lc, lv):
    diccionario_1 = {}
    for i in range(len(lc)):
        clave = lc[i]
        valor = lv[i]
        if clave in diccionario_1:
            # Si la clave ya existe en el diccionario, agrega el valor a una lista
            diccionario_1[clave].append(valor)
        else:
            # Si la clave no existe en el diccionario, crea una nueva entrada
            diccionario_1[clave] = [valor]
    return diccionario_1

#Funcion para ordenar un diccionario por valor
def ordenar_diccionario_por_valor(dic):
    diccionario =dic
    elementos_diccionario = diccionario.items()
    diccionario_ordenado = dict(sorted(elementos_diccionario, key=lambda t: t[1]))
    print("Diccionario ordenado:", diccionario_ordenado)
    return diccionario_ordenado

#Funcion para ordenar un diccionario por clave
def ordenar_diccionario_por_clave(dic):
    diccionario =dic
    elementos_diccionario = diccionario.items()
    diccionario_ordenado = dict(sorted(elementos_diccionario, key=lambda t: t[0]))
    print("Diccionario ordenado:", diccionario_ordenado)
    return diccionario_ordenado

#Funcion para ordenar datos con correspondencia 
def ordenar_con_correspondencia(l1, l2):
    n = len(l1)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if l1[j] < l1[i]:
                l1[i], l1[j] = l1[j], l1[i]
                l2[i], l2[j] = l2[j], l2[i]

    return l1, l2

#####CONTROL DE EJERCICIOS DEL TALLER

def punto_1():
    # Muestra la descripción del problema
    print('''Punto 1 (Se tiene una cantidad dada de ternas (3 valores numéricos por terna) correspondientes a los lados de triángulos, determinar si la suma de los perímetros 
        del segundo, cuarto equiláteros y segundo escaleno de acuerdo al orden de entrada, es un número Fibonacci, si no lo es determinar si es primo
        y su factorial.)''')
    
    # Indica al usuario que debe ingresar ciertos tipos de triángulos para resolver el ejercicio
    print("**A continuación, ingrese mínimo 4 triángulos equiláteros y 2 escalenos para desarrollar el ejercicio correctamente***")
    
    # Bucle para manejar la entrada de datos
    while True:
        try:
            # Solicita la cantidad de ternas a procesar
            cantidad_ternas = int(input("Cantidad de ternas a procesar: "))
            contar_equilateros = 0
            contar_escalenos = 0
            perimetro_equilatero = 0
            perimetro_escaleno = 0
            
            # Procesa cada terna de lados del triángulo
            for i in range(cantidad_ternas):
                lado_1 = int(input("Lado 1: "))
                lado_2 = int(input("Lado 2: "))
                lado_3 = int(input("Lado 3: "))
                
                if triangulo_equilatero(lado_1, lado_2, lado_3):
                    print("Triángulo equilátero")
                    contar_equilateros += 1
                    if contar_equilateros == 2:
                        perimetro_equilatero += lado_1 * 3
                    elif contar_equilateros == 4:
                        perimetro_equilatero += lado_1 * 3    
                    
                elif triangulo_escaleno(lado_1, lado_2, lado_3):
                    print("Triángulo escaleno")
                    contar_escalenos += 1
                    if contar_escalenos == 2:
                        perimetro_escaleno = lado_1 + lado_2 + lado_3

            # Calcula la suma de perímetros
            suma_perimetros = perimetro_equilatero + perimetro_escaleno
            print("Suma de perímetros del segundo, cuarto equilátero y el segundo escaleno = ", suma_perimetros)
            
            # Verifica si la suma de perímetros es un número Fibonacci
            if fibonaccis(suma_perimetros):
                print("Esta suma de perímetros SI es un número Fibonacci") 

            # Si no es un número Fibonacci, verifica si es primo y calcula su factorial
            if not fibonaccis(suma_perimetros):
                print("Esta suma de perímetros NO es un número Fibonacci")
                if es_primo(suma_perimetros):
                    print("Esta suma de perímetros SI es un número primo")
                    print("El factorial de esta suma de perímetros es: ", factorial(suma_perimetros))
                else:
                    print("Esta suma de perímetros NO es un número primo") 
            break
        except ValueError:
            print("Has digitado algún carácter erróneo, por favor inténtalo de nuevo")
            

def punto_3():
    print("PUNTO 3 (Se tienen dos listas, crear una nueva lista con los PRIMOS COMUNES SIN REPETIR)")

    # Leer dos listas de valores numéricos
    lista_1 = leer_lista()
    lista_2 = leer_lista()

    lista_creada = [] # Para almacenar los primos comunes sin repetir

    for i in range(len(lista_1)):
        if es_primo(lista_1[i]): # Verificar si el número en lista_1 es primo
            dato = lista_1[i] in lista_2 # Comprobar si el número se encuentra en lista_2
            if dato == True: # Si el número está en lista_2
                dato_2 = lista_1[i] in lista_creada # Verificar si el número ya está en lista_creada
                if dato_2 == False: # Si el número no está en lista_creada
                    lista_creada.append(lista_1[i]) # Agregar el número a lista_creada

    print("Lista creada con los primos comunes sin repetir entre los dos vectores: ", lista_creada)
               

def punto_7():
    print("PUNTO 7 (Se tienen un vector con datos numéricos donde hay varios repetidos, hallar la multiplicación con sumas del primo que más se repite con el primo que menos se repite.)")
    
    # Leer una lista de valores numéricos
    lista_1 = leer_lista()
    contados = [] # Para almacenar los números primos
    contador_contados = [] # Para contar cuántas veces se repiten los números primos

    # Buscar números primos y contar cuántas veces se repiten
    for i in range(len(lista_1)):
        if es_primo(lista_1[i]):
            dato = lista_1[i]
            if dato not in contados:
                contados.append(dato)
                contador_contados.append(1)
            else:
                contador_contados[contados.index(dato)] += 1

    contados, contador_contados = ordenar_con_correspondencia(contados, contador_contados)

    print("Primo que más veces se repite: ", contados[-1], " Con ", contador_contados[-1], " veces")            
    print("Primo que menos veces se repite: ", contados[0], " Con ", contador_contados[0], " veces")

    limite = contados[-1]
    c = 1
    multiplicacion = 0

    # Realizar la multiplicación con sumas del primo que menos se repite con el primo que más se repite
    while c <= limite:
        multiplicacion += contados[0]
        c += 1

    print("Su multiplicación con sumas es: ", multiplicacion)
 

def punto_11():
    print("PUNTO 11 (Determinar si el primo 2 y el primo 4 según el recorrido por filas de la matriz, son consecutivos, es decir, no hay un número primo entre los dos) ")
    
    # Leer una matriz de valores numéricos
    matriz = leer_matriz()

    si_primo = 0

    # Buscar el segundo y cuarto primo en el recorrido por filas de la matriz
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if es_primo(matriz[i][j]):
                si_primo += 1
                if si_primo == 2:
                    primo_segundo = matriz[i][j]
                elif si_primo == 4:
                    primo_cuarto = matriz[i][j]

    print("Segundo primo de la matriz:", primo_segundo, "Cuarto primo de la matriz:", primo_cuarto)

    # Asegurarse de que el segundo primo sea menor que el cuarto primo
    if primo_cuarto < primo_segundo:
        aux = primo_segundo
        primo_segundo = primo_cuarto
        primo_cuarto = aux

    c = primo_segundo + 1
    b = 0

    # Verificar si hay algún número primo entre el segundo y cuarto primo
    while c < primo_cuarto:
        if es_primo(c):
            b = 1
            break
        else:
            c += 1

    if b == 0:
        print("Estos son consecutivos")
    else:
        print("Estos NO son consecutivos")

                                  
def punto_13():
    print("PUNTO 13 (Se tiene un conjunto y una matriz con datos numéricos, hallar el primo mayor del conjunto y su factorial y llenar este valor en las posiciones comprendidas entre el par menor y el Fibonacci mayor de la matriz)")

    # Llenar el conjunto con valores ingresados desde el teclado
    conjunto = llenar_conjunto_desde_teclado()

    # Leer una matriz de valores numéricos
    matriz = leer_matriz()

    si_primo = 0

    # Buscar el primo mayor en el conjunto
    for elemento in conjunto:
        if es_primo(elemento):
            si_primo += 1
            if si_primo == 1:
                primo_mayor = int(elemento)
            else:
                if int(elemento) > primo_mayor:
                    primo_mayor = int(elemento)

    su_factorial = factorial(primo_mayor)
    print("Primo mayor del conjunto:", primo_mayor, "Su factorial =", su_factorial)

    si_par = 0
    si_fibonacci = 0
    par_menor = float('inf')  # Usamos float('inf') como valor inicial para representar un número infinito
    fibonacci_mayor = 0
    par_menor_fila = 0
    par_menor_columna = 0
    fibonacci_mayor_fila = 0
    fibonacci_mayor_columna = 0

    # Buscar el par menor y el Fibonacci mayor en la matriz
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] % 2 == 0:
                si_par += 1
                if matriz[i][j] < par_menor:
                    par_menor = matriz[i][j]
                    par_menor_fila = i
                    par_menor_columna = j

            if fibonaccis(matriz[i][j]):
                si_fibonacci += 1
                if matriz[i][j] > fibonacci_mayor:
                    fibonacci_mayor = matriz[i][j]
                    fibonacci_mayor_fila = i
                    fibonacci_mayor_columna = j

    print("Par menor de la matriz:", par_menor, "Su posicion:", "Fila:", par_menor_fila, "Columna:", par_menor_columna)
    print("Fibonacci mayor de la matriz:", fibonacci_mayor, "Su posicion:", "Fila:", fibonacci_mayor_fila, "Columna:", fibonacci_mayor_columna)

    # Reemplazar el valor factorial en la matriz en la región comprendida entre el par menor y el Fibonacci mayor
    for i in range(par_menor_fila, fibonacci_mayor_fila + 1):
        for j in range(par_menor_columna, fibonacci_mayor_columna + 1):
            matriz[i][j] = su_factorial

    # Imprimir la matriz con los valores actualizados
    for fila in matriz:
        print(fila)


def punto_15():
    print("PUNTO 15 (Se tienen dos matrices con datos numéricos Formar un diccionario con los primos como clave y las veces que aparecen como valor, ordenado por la clave.)")
    matriz_1 = leer_matriz()
    matriz_2 = leer_matriz()
    lista_primos = []            # Lista para almacenar los números primos encontrados
    lista_primos_contados = []   # Lista para contar cuántas veces se repite cada número primo

    # Recorrer la primera matriz (matriz_1) en busca de números primos
    for i in range(len(matriz_1)):
        for j in range(len(matriz_1[i])):
            if es_primo(matriz_1[i][j]):
                dato_actual = matriz_1[i][j]

                # Actualizar la lista de números primos y su contador
                if dato_actual not in lista_primos:
                    lista_primos.append(dato_actual)
                    lista_primos_contados.append(1)
                else:
                    lista_primos_contados[lista_primos.index(dato_actual)] += 1

    # Recorrer la segunda matriz (matriz_2) en busca de números primos
    for i in range(len(matriz_2)):
        for j in range(len(matriz_2[i])):
            if es_primo(matriz_2[i][j]):
                dato_actual = matriz_2[i][j]

                # Actualizar la lista de números primos y su contador
                if dato_actual not in lista_primos:
                    lista_primos.append(dato_actual)
                    lista_primos_contados.append(1)
                else:
                    lista_primos_contados[lista_primos.index(dato_actual)] += 1

    # Ordenar la lista de números primos y sus contadores de acuerdo a las claves (números primos)
    lista_primos, lista_primos_contados = ordenar_con_correspondencia(lista_primos, lista_primos_contados)

    # Formar un diccionario con los números primos como claves y las veces que se repiten como valores
    diccionario_resultante = formar_diccionario_listas(lista_primos, lista_primos_contados)

    print("Diccionario resultante con los primos como claves y las veces que se repiten como valores: ", diccionario_resultante)


def punto_17():
    print('''PUNTO 17 (Se tienen tres cadenas con caracteres numéricos y alfabéticos, formar dos diccionarios asi:
Diccionario 1 con clave dígito y valor las veces que se repite, ordenado ascendentemente por valor 
Diccionario 2 con clave carácter y valor las veces que se repite, ordenado ascendentemente por clave)''')
    cadena_1 = input("Ingresa su primera cadena de caracteres: ")
    cadena_2 = input("Ingrese su segunda cadena de caracteres: ")
    cadena_3 = input("Ingrese su tercer cadena de caracteres: ")

    # Inicialización de listas y contadores para dígitos y caracteres.
    lista_digitos = []
    contador_digitos = []
    lista_caracteres = []
    contador_caracteres = []

    # Procesar cadena_1 para contar dígitos y caracteres.
    for caracter in cadena_1:
        if caracter.isdigit():
            dato_actual = caracter
            if dato_actual not in lista_digitos:
                lista_digitos.append(dato_actual)
                contador_digitos.append(1)
            else:
                contador_digitos[lista_digitos.index(dato_actual)] += 1
        elif caracter.isalpha():
            dato_actual_2 = caracter
            if dato_actual_2 not in lista_caracteres:
                lista_caracteres.append(dato_actual_2)
                contador_caracteres.append(1)
            else:
                contador_caracteres[lista_caracteres.index(dato_actual_2)] += 1

    # Procesar cadena_2 de manera similar a cadena_1.
    for caracter in cadena_2:
        if caracter.isdigit():
            dato_actual = caracter
            if dato_actual not in lista_digitos:
                lista_digitos.append(dato_actual)
                contador_digitos.append(1)
            else:
                contador_digitos[lista_digitos.index(dato_actual)] += 1
        elif caracter.isalpha():
            dato_actual_2 = caracter
            if dato_actual_2 not in lista_caracteres:
                lista_caracteres.append(dato_actual_2)
                contador_caracteres.append(1)
            else:
                contador_caracteres[lista_caracteres.index(dato_actual_2)] += 1

    # Procesar cadena_3 de manera similar a cadena_1 y cadena_2.
    for caracter in cadena_3:
        if caracter.isdigit():
            dato_actual = caracter
            if dato_actual not in lista_digitos:
                lista_digitos.append(dato_actual)
                contador_digitos.append(1)
            else:
                contador_digitos[lista_digitos.index(dato_actual)] += 1
        elif caracter.isalpha():
            dato_actual_2 = caracter
            if dato_actual_2 not in lista_caracteres:
                lista_caracteres.append(dato_actual_2)
                contador_caracteres.append(1)
            else:
                contador_caracteres[lista_caracteres.index(dato_actual_2)] += 1

    # Formar diccionarios a partir de las listas de dígitos y caracteres, y ordenarlos.
    diccionario_desordenado_digitos = formar_diccionario_listas(lista_digitos, contador_digitos)
    diccionario_resultante_digitos_ordenado = ordenar_diccionario_por_valor(diccionario_desordenado_digitos)
    diccionario_desordenado_caracteres = formar_diccionario_listas(lista_caracteres, contador_caracteres)
    diccionario_resultante_caracteres_ordenado = ordenar_diccionario_por_clave(diccionario_desordenado_caracteres)

    print("Diccionario 1 resultante de dígitos ordenados por valor: ", diccionario_resultante_digitos_ordenado)
    print("Diccionario 2 resultante de caracteres ordenado por clave: ", diccionario_resultante_caracteres_ordenado)


def punto_19():
    print('''PUNTO 19 (Se tienen un vector y una matriz con datos numéricos y repetidos encontrar:
            el par mayor y las veces que se repite
            el primo menor y las veces que se repite
            el Fibonacci menor y las veces que se repite
            Con estos datos hallar:
            El factorial de la suma del par y del primo
            La multiplicación con sumas de los contadores del primo y del Fibonacci.
            )''')
    lista = leer_lista()  # Se lee un vector de datos numéricos.
    matriz = leer_matriz()  # Se lee una matriz de datos numéricos.

    # Inicialización de variables para par, primo y Fibonacci.
    es_par = 0
    lista_par = []
    contador_par = []
    si_primo = 0
    lista_primo = []
    contador_primo = []
    es_fibonacci = 0
    lista_fibonacci = []
    contador_fibonacci = []

    # Recorrido del vector para encontrar par, primo y Fibonacci.
    for i in range(len(lista)):
        if lista[i] % 2 == 0:  # Verifica si el número es par.
            # Actualiza el mayor número par.
            es_par += 1
            if es_par == 1:
                par_mayor = lista[i]
            elif lista[i] > par_mayor:
                par_mayor = lista[i]
            dato_actual = lista[i]
            if dato_actual not in lista_par:  # Agrega el número a la lista si no está presente.
                lista_par.append(dato_actual)
                contador_par.append(1)
            else:
                contador_par[lista_par.index(dato_actual)] += 1  # Incrementa el contador si ya está en la lista.

        if es_primo(lista[i]):  # Verifica si el número es primo.
            # Actualiza el menor número primo.
            si_primo += 1
            if si_primo == 1:
                primo_menor = lista[i]
            elif lista[i] < primo_menor:
                primo_menor = lista[i]
            dato_actual = lista[i]
            if dato_actual not in lista_primo:  # Agrega el número a la lista si no está presente.
                lista_primo.append(dato_actual)
                contador_primo.append(1)
            else:
                contador_primo[lista_primo.index(dato_actual)] += 1  # Incrementa el contador si ya está en la lista.

        if fibonaccis(lista[i]):  # Verifica si el número es un número de Fibonacci.
            # Actualiza el menor número de Fibonacci.
            es_fibonacci += 1
            if es_fibonacci == 1:
                fibonacci_menor = lista[i]
            elif lista[i] < fibonacci_menor:
                fibonacci_menor = lista[i]
            dato_actual = lista[i]
            if dato_actual not in lista_fibonacci:  # Agrega el número a la lista si no está presente.
                lista_fibonacci.append(dato_actual)
                contador_fibonacci.append(1)
            else:
                contador_fibonacci[lista_fibonacci.index(dato_actual)] += 1  # Incrementa el contador si ya está en la lista.

    # Recorrido de la matriz para encontrar par, primo y Fibonacci, con lógica similar a la del vector.
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] % 2 == 0:
                es_par += 1
                if es_par == 1:
                    par_mayor = matriz[i][j]
                elif matriz[i][j] > par_mayor:
                    par_mayor = matriz[i][j]
                dato_actual = matriz[i][j]
                if dato_actual not in lista_par:
                    lista_par.append(dato_actual)
                    contador_par.append(1)
                else:
                    contador_par[lista_par.index(dato_actual)] += 1

            if es_primo(matriz[i][j]):
                si_primo += 1
                if si_primo == 1:
                    primo_menor = matriz[i][j]
                elif matriz[i][j] < primo_menor:
                    primo_menor = matriz[i][j]
                dato_actual = matriz[i][j]
                if dato_actual not in lista_primo:
                    lista_primo.append(dato_actual)
                    contador_primo.append(1)
                else:
                    contador_primo[lista_primo.index(dato_actual)] += 1

            if fibonaccis(matriz[i][j]):
                es_fibonacci += 1
                if es_fibonacci == 1:
                    fibonacci_menor = matriz[i][j]
                elif matriz[i][j] < fibonacci_menor:
                    fibonacci_menor = matriz[i][j]
                dato_actual = matriz[i][j]
                if dato_actual not in lista_fibonacci:
                    lista_fibonacci.append(dato_actual)
                    contador_fibonacci.append(1)
                else:
                    contador_fibonacci[lista_fibonacci.index(dato_actual)] += 1

    # Ordenar y obtener el par mayor, el primo menor y el Fibonacci menor.
    lista_par, contador_par = ordenar_con_correspondencia(lista_par, contador_par)
    lista_primo, contador_primo = ordenar_con_correspondencia(lista_primo, contador_primo)
    lista_fibonacci, contador_fibonacci = ordenar_con_correspondencia(lista_fibonacci, contador_fibonacci)
    print("Par mayor:", lista_par[-1], ", Veces que se repitió:", contador_par[-1])
    print("Primo menor:", lista_primo[0], ", Veces que se repitió:", contador_primo[0])
    print("Fibonacci menor: ", lista_fibonacci[0], ", Veces que se repitió:", contador_fibonacci[0])

    # Calcular el factorial de la suma del par mayor y el primo menor.
    suma_par_y_primo = lista_par[-1] + lista_primo[0]
    factorial_suma = factorial(suma_par_y_primo)
    print("Suma del par mayor + el primo menor es: ", suma_par_y_primo, " Y su factorial es: ", factorial_suma)

    # Calcular la multiplicación con sumas de los contadores del primo y el Fibonacci menor.
    multiplicacion_suma = contador_primo[0]
    c = 1
    while c < contador_fibonacci[0]:
        multiplicacion_suma += contador_primo[0]
        c += 1
    print("La multiplicación con sumas entre las veces que se repite el primo menor y el Fibonacci menor= ", multiplicacion_suma)


#####EJERCICIOS DE CADENAS
def leer_cadena():
    while True:
        try:
            cadena=input("Ingrese su cadena de caracteres: ")
            return cadena
            break
        except ValueError:
            print("Has digitado algun caracter erroneo, por favor intentalo de nuevo") 

def cadena_punto_1():
    print("se tiene una cadena, contar las veces que se repite un caracter")
    cadena=leer_cadena()
    contar=input("caracter a contar: ")
    print(cadena.count(contar))

def cadena_punto_2():
    print("se tiene una cadena ordenarla en forma ascendente y en forma descendente ")
    cadena=leer_cadena()
    cadena_lista=list(cadena)
    cadena_2_lista=list(cadena)
    cadena_lista.sort(reverse=True)
    cadena_2_lista.sort()
    cadena_entregada_ordenada_descendente=" ".join(cadena_lista)
    cadena_entregada_ordenada_ascendente=" ".join(cadena_2_lista)
    print("Cadena ordenada de forma descendente: ",cadena_entregada_ordenada_descendente)
    print("Cadena ordenada de forma ascendente: ",cadena_entregada_ordenada_ascendente)

def cadena_punto_3():
    print("Convertir una cadena dada a mayusculas y minusculas")
    cadena=leer_cadena()
    minusculas=cadena.lower()
    print(minusculas)
    mayusculas=cadena.upper()
    print(mayusculas)

def cadena_punto_4():
    print('''de una cadena dada donde hay digitos y caracteres alfabeticos formas dos cadenas, cadena 1 con los digitos sin repetidos
          cadena 2 con los alfabeticos sin repetidos''')
    cadena=leer_cadena()
    digitos=[] #creamos una lista para poder addicionar caracteres
    alfabetico=[] #ya que una cadena es inmodificable 
    for caracter in cadena:
        if caracter.isdigit():
            dato= caracter in digitos
            if dato==False:
                digitos.append(caracter)
        elif caracter.isalpha():
            dato= caracter in alfabetico
            if dato==False:
                alfabetico.append(caracter)

    cadena_digitos= ''.join(digitos) #utilizamos join para convertir listas o conjuntos a cadenas
    cadena_alfabetico=''.join(alfabetico)
    print("Cadena de digitos sin repetirlos: ",cadena_digitos)
    print("Cadena de alfabeticos sin repetirlos: ",cadena_alfabetico)

def cadena_punto_5():
    # Muestra la descripción del problema
    print('''Se tienen dos cadenas, formar dos cadenas así: cadena 1 con los dígitos no comunes de las dos cadenas 
          cadena 2 con las letras comunes de las dos cadenas, ambas sin repetir''')
    
    # Lee dos cadenas desde la entrada
    cadena_1 = leer_cadena()
    cadena_2 = leer_cadena()
    
    lista_1 = []  # Almacena dígitos no comunes
    lista_2 = []  # Almacena letras comunes
    
    # Recorre la primera cadena
    for caracter_1 in cadena_1:
        if caracter_1.isdigit():
            # Verifica si el dígito no está en la segunda cadena
            if caracter_1 not in cadena_2:
                # Verifica si el dígito no está en la lista 1
                if caracter_1 not in lista_1:
                    lista_1.append(caracter_1)
        elif caracter_1.isalpha():
            # Verifica si el carácter está en la segunda cadena
            if caracter_1 in cadena_2:
                # Verifica si el carácter no está en la lista 2
                if caracter_1 not in lista_2:
                    lista_2.append(caracter_1)            
    
    # Recorre la segunda cadena
    for caracter_2 in cadena_2:
        if caracter_2.isdigit():
            # Verifica si el dígito no está en la primera cadena
            if caracter_2 not in cadena_1:
                # Verifica si el dígito no está en la lista 1
                if caracter_2 not in lista_1:
                    lista_1.append(caracter_2)
        elif caracter_2.isalpha():
            # Verifica si el carácter está en la primera cadena
            if caracter_2 in cadena_1:
                # Verifica si el carácter no está en la lista 2
                if caracter_2 not in lista_2:
                    lista_2.append(caracter_2)            
    
    # Convierte las listas en cadenas
    cadena_digitos = ''.join(lista_1)
    cadena_letras = ''.join(lista_2)
    
    # Muestra las cadenas resultantes
    print("Cadena 1 con dígitos no comunes sin repetir: ", cadena_digitos)
    print("Cadena 2 con letras comunes sin repetir: ", cadena_letras)


def cadena_punto_6():
    print("determinar cuantas palabras hay en un parrafo ")
    parrafo=leer_cadena()
    palabras = set()
    parrafo = parrafo.lower()  # Convertir todo a minúsculas para tratar las palabras como únicas

    # Separar el párrafo en palabras
    palabras_en_parrafo = parrafo.split()

    for palabra in palabras_en_parrafo:
        # Limpiar la palabra de caracteres no alfabéticos (Solo dejamos letras)
        palabra = ''.join(c for c in palabra if c.isalpha()) # Esto es una expresión de comprensión de listas.
                #Recorre cada carácter c en la variable palabra. Básicamente, está tomando cada carácter de la palabra uno por uno.
  
        # Agregar la palabra al conjunto si no está vacía
        if palabra:
            palabras.add(palabra)

    print("Hay ",len(palabras)," Palabras en el anterior parrafo") 

def cadena_punto_7():
    print("reemplazar un caracter de una cadena por otro caracter dado")
    cadena=leer_cadena()
    lista=list(cadena)
    dato_reemplazar=input("Caracter que desea reemplzar de la cadena ingresada: ")
    dato_ingresar=input("Caracter por el cual reemplazara el anterior caracter seleccionado: ")    
    if dato_reemplazar in lista:
        posicion=lista.index(dato_reemplazar)
        lista.remove(dato_reemplazar)
        lista.insert(posicion,dato_ingresar)
    else:
        print("El dato que desea reemplazar no se encuentra en la cadena que ha ingresado")

    cadena_cambiada=''.join(lista)
    print("Cadena resultante: ", cadena_cambiada) 

def cadena_punto_8():
    print("Reemplazar varios caracteres por otros")
    cadena = leer_cadena()

    while True:
        dato_reemplazar = input("Secuencia que desea reemplazar de la cadena ingresada: ")
        
        
        dato_ingresar = input("Secuencia por la cual reemplazará la anterior secuencia seleccionada: ")
        
        cadena = cadena.replace(dato_reemplazar, dato_ingresar) #REPLACE:  forma de buscar y reemplazar texto en una cadena
        #replace(subcadena_a_buscar, subcadena_de_reemplazo)
        break

    print("Cadena resultante:", cadena)

def cadena_punto_9():
    print("Determinar cuál es el carácter que más se repite (Por favor, ingrese más de 2 caracteres)")
    cadena = leer_cadena()

    if len(cadena) < 2:
        print("La cadena debe contener al menos 2 caracteres.")
        return  # Salir de la función si la cadena es demasiado corta

    lista = list(cadena)
    contados = []
    contador = []

    for i in range(len(lista)):
        dato_actual = lista[i]
        if dato_actual not in contados:
            contados.append(dato_actual)
            contador.append(1)
        else:
            contador[contados.index(dato_actual)] += 1

    for i in range(len(contador)):
        for j in range(i + 1, len(contador)):
            if contador[j] > contador[i]:  # Organizar de MAYOR A MENOR
                contador[i], contador[j] = contador[j], contador[i]
                contados[i], contados[j] = contados[j], contados[i]

    print("Carácter que más se repite: '", contados[0], "' Con: ", contador[0], " Veces")

######EJERCICIOS CON DICCIONARIOS
def obtener_diccionario():
    lista = leer_lista()
    diccionario = {}
    for num in lista:
        if num in diccionario:
            diccionario[num] += 1
        else:
            diccionario[num] = 1
    print("Diccionario resultante:", diccionario)
    return diccionario

def diccionario_punto_1():
    print("Se tiene una lista con datos numericos repetidos, formar un diccionario con CLAVE numero y VALOR las veces que se repite")
    obtener_diccionario()

def diccionario_punto_2():
    print('''Se tienen 2 listas, formar dos diccionarios asi:
          (1). Con los primos comunes como claves y su respectivo factorial como valor
          (2). Con los fibonaccis no comunes como claves y los pares menores que el respectivo fibonacci como valor''')
    lista_1 = leer_lista()  # Se lee la primera lista de números.
    lista_2 = leer_lista()  # Se lee la segunda lista de números.
    primos_comunes = []  # Lista para almacenar los primos comunes entre ambas listas.
    factoriales_primos = []  # Lista para almacenar los factoriales correspondientes a los primos comunes.
    fibonaccis_no_comunes = {}  # Diccionario para almacenar los números de Fibonacci no comunes y sus pares menores.

    for i in range(len(lista_1)):
        dato_actual = lista_1[i]
        if es_primo(dato_actual):  # Verifica si el número es primo.
            if dato_actual in lista_2:  # Comprueba si el número está en la segunda lista.
                if dato_actual not in primos_comunes:  # Si no está en la lista de primos comunes, se agrega.
                    primos_comunes.append(dato_actual)

        if fibonaccis(dato_actual):  # Verifica si el número es un número de Fibonacci.
            if dato_actual not in lista_2:  # Comprueba si el número no está en la segunda lista.
                if dato_actual not in fibonaccis_no_comunes:  # Si no está en el diccionario, se agrega como clave.
                    fibonaccis_no_comunes[dato_actual] = []
            else:
                if dato_actual not in primos_comunes:  # Si el número no está en la lista de primos comunes, se agrega al diccionario.
                    fibonaccis_no_comunes[dato_actual] = []

    for i in range(len(lista_2)):
        dato_actual = lista_2[i]
        if fibonaccis(dato_actual):  # Verifica si el número es un número de Fibonacci.
            if dato_actual not in lista_1:  # Comprueba si el número no está en la primera lista.
                if dato_actual not in fibonaccis_no_comunes:  # Si no está en el diccionario, se agrega como clave.
                    fibonaccis_no_comunes[dato_actual] = []
            else:
                if dato_actual not in primos_comunes:  # Si el número no está en la lista de primos comunes, se agrega al diccionario.
                    fibonaccis_no_comunes[dato_actual] = []

    # Calcular los factoriales de los primos comunes y almacenarlos en la lista factoriales_primos.
    for i in range(len(primos_comunes)):
        dato_factorial = factorial(primos_comunes[i])
        factoriales_primos.append(dato_factorial)

    # Calcular los pares menores de los números de Fibonacci no comunes y almacenarlos en el diccionario fibonaccis_no_comunes.
    for i in range(len(fibonaccis_no_comunes)):
        c = list(fibonaccis_no_comunes.keys())[i] - 1
        while c > 0:
            if c % 2 == 0:
                fibonaccis_no_comunes[list(fibonaccis_no_comunes.keys())[i]].append(c)
            c -= 1

    diccionario_1 = formar_diccionario_listas_posibles_claves_repetidas(primos_comunes, factoriales_primos)

    # Escribir los resultados
    print("Diccionario 1 con primos comunes como claves y sus factoriales como valores:", diccionario_1)
    print("Diccionario 2 con Fibonacci no comunes como claves y los pares menores de cada número:", fibonaccis_no_comunes)


def diccionario_punto_3():
    # Se imprime una descripción de la tarea a realizar
    print('''Se tiene una cadena donde hay caracteres numéricos y alfabéticos, formar 2 diccionarios así: 
          (1). con los dígitos como claves y las veces que se repiten como valor
          (2). con las letras como claves y las veces que se repiten como valor''')
    
    # Se solicita al usuario que ingrese una cadena que contenga caracteres numéricos y alfabéticos
    cadena_1 = input("Digite su respectiva cadena (debe contener caracteres numéricos y alfabéticos): ")
    
    # Se inicializan listas para almacenar los dígitos y letras encontrados, así como sus conteos
    lista_digitos = []
    contador_digitos = []
    lista_caracteres = []
    contador_caracteres = []

    # Se recorre la cadena para separar los dígitos y letras y contar su ocurrencia
    for caracter in cadena_1:
        if caracter.isdigit():
            dato_actual = caracter
            if dato_actual not in lista_digitos:
                lista_digitos.append(dato_actual)
                contador_digitos.append(1)
            else:
                contador_digitos[lista_digitos.index(dato_actual)] += 1
        elif caracter.isalpha():
            dato_actual_2 = caracter
            if dato_actual_2 not in lista_caracteres:
                lista_caracteres.append(dato_actual_2)
                contador_caracteres.append(1)
            else:
                contador_caracteres[lista_caracteres.index(dato_actual_2)] += 1

    # Se llama a la función formar_diccionario_listas para crear los diccionarios requeridos
    diccionario_1 = formar_diccionario_listas(lista_digitos, contador_digitos)  
    diccionario_2 = formar_diccionario_listas(lista_caracteres, contador_caracteres)

    # Se imprime el diccionario con los dígitos como clave y sus conteos
    print("Dicionario 1 con los dígitos como clave y las veces que se repite como valor: ", diccionario_1)
    
    # Se imprime el diccionario con las letras como clave y sus conteos
    print("Dicionario 2 con las letras como clave y las veces que se repiten como valor: ", diccionario_2)


#### Control de puntos del parcial 1 (de la mañana)

def punto_1_parcial_am():
    print('''Se tiene un vector y una matriz con datos numéricos, buscar un dato en el vector que tiene estas condiciones:
El dato es el segundo Fibonacci de un rango en un vector cuyos límites están determinados por el primo1 y primo2 presentes 
en el rango de la matriz comprendido entre el mayor y el menor es esta.
Mostrar el dato y su posición.
''')
    vector=[7,7,7,4,8,4,5,6,4,4,4,4]
    print("Vector generado: ",vector)
    matriz=[[4,4,4,4],[20,7,4,3],[4,4,4,4],[4,4,1,4]]
    print("Matriz generada: ",matriz)
    # Encontrar el número menor y el número mayor en la matriz
    numero_menor = min(min(fila) for fila in matriz)
    numero_mayor = max(max(fila) for fila in matriz)

    # Encontrar los números primos en el rango de la matriz
    primos_en_rango = [num for num in range(numero_menor, numero_mayor + 1) if es_primo(num)]

    # Encontrar el segundo Fibonacci en el vector que está en el rango de primos
    segundo_fibonacci = None
    posicion = -1
    for i, valor in enumerate(vector):
        if valor in primos_en_rango and fibonaccis(valor):
            if segundo_fibonacci is None:
                segundo_fibonacci = valor
                posicion = i

    print("Dato encontrado: ",segundo_fibonacci," Su posicion: ",posicion) 
def punto_2_parcial_am():
    print('''Se tiene un diccionario con la siguiente información
Clave numero entero
Valor lista de números
Hallar la clave del primo mayor y Fibonacci menor que están en las listas de los valores y formar una lista con los pares
 comprendidos entre estos dos valores y el promedio de estos.
''')
    # Definimos un diccionario con claves y listas de valores
    diccionario = {3: [4, 4, 19], 4: [13, 4, 4], 9: [4, 5, 11], 13: [2, 4, 4, 8]}
    print("Diccionario generado: ", diccionario)

    # Extraemos las listas de valores y las claves del diccionario
    lista_valores = list(diccionario.values())
    lista_claves = list(diccionario.keys())

    # Inicializamos variables para rastrear números primos y números de Fibonacci
    si_hay_primo = 0
    si_hay_fibonacci = 0
    primo_mayor = 0
    fibonacci_menor = 0

    # Recorremos las listas de valores para encontrar el primo mayor y el Fibonacci menor
    for i in range(len(lista_valores)):
        for j in range(len(lista_valores[i])):
            if es_primo(lista_valores[i][j]):
                si_hay_primo += 1
                if si_hay_primo == 1:
                    primo_mayor = lista_valores[i][j]
                else:
                    if lista_valores[i][j] > primo_mayor:
                        primo_mayor = lista_valores[i][j]
            elif fibonaccis(lista_valores[i][j]):
                si_hay_fibonacci += 1
                if si_hay_fibonacci == 1:
                    fibonacci_menor = lista_valores[i][j]
                else:
                    if lista_valores[i][j] < fibonacci_menor:
                        fibonacci_menor = lista_valores[i][j]

    # Inicializamos variables para rastrear las claves de los valores encontrados
    clave_fibonacci_menor = None
    clave_primo_mayor = None

    # Buscamos las claves en el diccionario para los valores encontrados
    for clave in lista_claves:
        if diccionario[clave].count(fibonacci_menor) > 0:
            clave_fibonacci_menor = clave
        if diccionario[clave].count(primo_mayor) > 0:
            clave_primo_mayor = clave

    # Escribimos los resultados
    print("El primo mayor es:", primo_mayor, "y su clave en el diccionario es:", clave_primo_mayor)
    print("El valor Fibonacci menor es:", fibonacci_menor, "y su clave en el diccionario es:", clave_fibonacci_menor)

    # Inicializamos variables para trabajar con los números pares
    pares_entre = []
    suma_pares = 0
    contador_pares = 0

    # Verificamos si se encontraron ambas claves
    if clave_fibonacci_menor is not None and clave_primo_mayor is not None:
        valores_fibonacci = diccionario[clave_fibonacci_menor]
        valores_primo = diccionario[clave_primo_mayor]
        for valor in valores_fibonacci + valores_primo:
            if valor % 2 == 0:
                pares_entre.append(valor)
                suma_pares += valor
                contador_pares += 1

    # Calculamos el promedio de los números pares
    promedio_pares = suma_pares / contador_pares
    print("Pares comprendidos entre el Fibonacci menor y el primo mayor:", pares_entre)
    print("Promedio de los pares:", promedio_pares)


def punto_3_parcial_am():
    print('''Se tiene un diccionario con la siguiente información
Clave numero entero
Valor lista de números
Formar dos conjuntos asi:
Conjunto 1 con los número pares de la lista valor de aquellas claves que son primos 
Conjunto 2 con los número pares de la lista valor de aquella claves que son fibonacci
Con estos dos conjuntos formar dos cadenas
Cadena1 con los pares comunes
Cadena2 con la unión de los pares sin elementos comunes
''')
    diccionario = {3: [4, 4, 19], 4: [13, 4, 4], 9: [4, 5, 11], 13: [2, 4, 4, 8]}
    print("Diccionario generado: ",diccionario)
    # Encontrar claves que son primos y claves que son Fibonacci
    claves_primos = []
    claves_fibonacci = []
    for clave in diccionario:
        if es_primo(clave):
            claves_primos.append(clave)
        if fibonaccis(clave):
            claves_fibonacci.append(clave)
    # Crear Conjunto 1 con los números pares de las listas valor de claves primos
    conjunto_1 = set()
    for clave in claves_primos:
        valores = diccionario[clave]
        for valor in valores:
            if valor % 2 == 0:
                conjunto_1.add(valor)
    # Crear Conjunto 2 con los números pares de las listas valor de claves Fibonacci
    conjunto_2 = set()
    for clave in claves_fibonacci:
        valores = diccionario[clave]
        for valor in valores:
            if valor % 2 == 0:
                conjunto_2.add(valor)
    # Crear Cadena con los pares comunes entre Conjunto 1 y Conjunto 2
    cadena_pares_comunes = ", ".join(str(valor) for valor in conjunto_1.intersection(conjunto_2))

    # Crear Cadena con la unión de los pares de Conjunto 1 y Conjunto 2 (sin elementos comunes)
    cadena_union_pares = ", ".join(str(valor) for valor in conjunto_1.union(conjunto_2))
    print("Conjunto 1 (Pares de claves primos):", conjunto_1)
    print("Conjunto 2 (Pares de claves Fibonacci):", conjunto_2)
    print("Cadena 1 (Pares comunes):", cadena_pares_comunes)
    print("Cadena 2 (Unión de pares sin elementos comunes):", cadena_union_pares)

#### Control puntos parcial 2 (de la tarde)

def punto_1_parcial_pm():
    print('''1.Se tiene un vector y una matriz con datos numéricos
Buscar un dato en una matriz.
El dato es el segundo primo de un rango de la matriz cuyos límites están determinados por el Fibonacci 1 y 2 del rango del vector determinado por el número mayor y menor de este.
Mostrar el dato y su posición

''')
    # Definimos una lista de números
    lista = [7, 7, 10, 4, 8, 4, 5, 6, 4, 2, 4, 4]
    print("Lista generada: ", lista)
    
    # Definimos una matriz de números
    matriz = [
        [4, 3, 5, 4],
        [4, 7, 4, 3],
        [4, 4, 4, 4],
        [4, 4, 8, 4]
    ]
    print("Matriz generada: ", matriz)
    
    # Inicializamos variables para encontrar el número mayor (may) y el número menor (men)
    may = None
    men = None
    
    # Recorremos la lista para encontrar el número mayor y el número menor
    for i in range(len(lista)):
        if may is None or lista[i] > may:
            may = lista[i]
            may_i = i
        if men is None or lista[i] < men:
            men = lista[i]
            men_i = i
    
    # Inicializamos variables para contar números de la secuencia de Fibonacci
    cont = 0
    fibo_1 = 0
    fibo_2 = 0
    
    # Verificamos si el número mayor y el número menor están en posiciones diferentes
    if may_i < men_i:
        # Recorremos la lista para encontrar los dos primeros números de Fibonacci
        while may_i < len(lista):
            if fibonaccis(lista[may_i]):
                cont += 1
                if cont == 1:
                    fibo_1 = lista[may_i]
                elif cont == 2:
                    fibo_2 = lista[may_i]
            may_i += 1
    
    # Buscamos las posiciones de los números de Fibonacci en la matriz
    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if matriz[i][j] == fibo_1:
                i_1 = i
                j_1 = j
            if matriz[i][j] == fibo_2:
                i_2 = i
                j_2 = j
    
    # Comparamos las posiciones para determinar el segundo número primo
    if i_1 < i_2:
        b = 0
        cont = 0
        i = i_1 + 1
        while i < len(matriz) - 1 and b == 0:
            while j_1 < len(matriz[0]) and b == 0:
                if i_1 == i_2 and j_1 == j_2:
                    b = 1
                else:
                    if es_primo(matriz[i_1][j_1]):
                        cont += 1
                        if cont == 2:
                            primo_2 = matriz[i_1][j_1]
                            primo_i = i_1
                            primo_j = j_1
                j_1 += 1
            j_1 = 0
            i_1 += 1
    else:
        if i_2 < i_1:
            b = 0
            cont = 0
            j_2 = j_2 + 1
            while i_2 < len(matriz) and b == 0:
                while j_2 < len(matriz[0]) and b == 0:
                    if i_2 == i_1 and j_2 == j_1:
                        b = 1
                    else:
                        if es_primo(matriz[i_2][j_2]):
                            cont += 1
                            if cont == 2:
                                primo_2 = matriz[i_2][j_2]
                                primo_i = i_2
                                primo_j = j_2
                    j_2 += 1
                j_2 = 0
                i_2 += 1
    
    # Mostramos el segundo número primo y sus coordenadas
    print(f"El segundo número primo encontrado es: {primo_2} y sus posiciones son: fila: {primo_i}, columna: {primo_j}")


def punto_2_parcial_pm():
    print('''Se tiene un diccionario con la siguiente información
Clave numero entero
Valor lista de números
Modificar las claves de la clave mayor y la clave menor con la siguiente información:
Clave mayor: conjunto1
Clave menor: conjunto2
Los  conjuntos están formados así:
Conjunto 1 con los número primos presentes en las diferentes listas sin repetidos 
Conjunto 2 con los número Fibonacci de las diferentes listas de valores sin repetidos

''')
    # Define un diccionario con valores de ejemplo
    diccionario = {5: [4, 7, 7, 5], 12: [9, 13, 8, 8], 8: [5, 5, 4, 34, 2], 2: [9, 5, 11, 11, 2]}
    clave_menor = None
    clave_mayor = None
    c = 1

    # Muestra el diccionario original
    print("Diccionario original: ", diccionario)

    # Encuentra la clave menor y la clave mayor en el diccionario
    for clave in diccionario:
        if c == 1:
            clave_menor = clave
            clave_mayor = clave
        else:
            if clave < clave_menor:
                clave_menor = clave
            elif clave > clave_mayor:
                clave_mayor = clave
        c += 1

    # Muestra la clave mayor y la clave menor
    print("Clave mayor:", clave_mayor, "Clave menor:", clave_menor)

    # Crea un conjunto de números primos a partir de los valores del diccionario
    conjunto_primos = set()
    for valores in diccionario.values():
        for valor in valores:
            if es_primo(valor):
                conjunto_primos.add(valor)

    # Muestra el conjunto de números primos
    print("Conjunto de números primos: ", conjunto_primos)

    # Crea un conjunto de números de Fibonacci a partir de los valores del diccionario
    conjunto_fibonaccis = set()
    for valores in diccionario.values():
        for valor in valores:
            if fibonaccis(valor):
                conjunto_fibonaccis.add(valor)

    # Muestra el conjunto de números de Fibonacci
    print("Conjunto de números de Fibonacci: ", conjunto_fibonaccis)

    # Actualiza el diccionario original con los conjuntos obtenidos
    for clave in diccionario:
        if clave == clave_mayor:
            diccionario[clave] = conjunto_primos
        elif clave == clave_menor:
            diccionario[clave] = conjunto_fibonaccis

    # Muestra el diccionario alterado
    print("Diccionario alterado: ", diccionario)
                    

def punto_3_parcial_pm():
    print('''3.	Se tiene un diccionario con la siguiente información
Clave numero entero
Valor lista de números
Ordenar las listas de los valores asi:
En orden ascendente aquellas claves que sean primos
En orden descendente aquellas claves que sen Fibonacci
Primero se ordenan primos y luego Fibonacci con los que resten, es decir, no se vuelven a ordenar los Fibonacci que son primos
''')
    diccionario = {4: [3, 2, 9, 6], 5: [14, 10, 2, 7], 13: [20, 12, 4], 11: [20, 10, 5, 30], 8: [2, 9, 4, 6], 21: [7, 2, 9], 3: [4, 8, 3]}
    print("Diccionario original: ",diccionario)
    primos = {}  # Diccionario para claves que son números primos
    fibonacci = {}  # Diccionario para claves que son números Fibonacci y no primos}

    # Separar las claves en los diccionarios correspondientes
    for clave, valores in diccionario.items():
        if es_primo(clave):
            primos[clave] = sorted(valores)
        elif fibonaccis(clave):
            fibonacci[clave] = sorted(valores, reverse=True)

    # Ordenar de manera ascendente los valores de las claves que son números primos
    primos_ordenados = dict(sorted(primos.items()))

    # Ordenar de manera descendente los valores de las claves que son números Fibonacci
    fibonacci_ordenados = dict(sorted(fibonacci.items(), reverse=True))

    # Combinar los diccionarios ordenados
    diccionario_ordenado = {**primos_ordenados, **fibonacci_ordenados}
    print("Diccionario ordenado en los valores: ",diccionario_ordenado)

######CONTROL DE MENUS
def menu_taller():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────MENU EJERCICIOS DEL TALLER────┐")
                print("│ 1. Ejercicio 1                   │")
                print("│ 3. Ejercicio 3                   │")
                print("│ 5. Ejercicio 5                   │")
                print("│ 7. Ejercicio 7                   │")
                print("│ 9. Ejercicio 9                   │")
                print("│ 11. Ejercicio 11                 │")
                print("│ 13. Ejercicio 13                 │")
                print("│ 15. Ejercicio 15                 │")
                print("│ 17. Ejercicio 17                 │")
                print("│ 19. Ejercicio 19                 │")
                print("│                                  │")
                print("│───────by. *Franklin Villota* ────│")
                print("│                                  │")
                print("│ (0). Atrás                       │")
                print("└──────────────────────────────────┘")
                opcion=int(input('Elija una opcion: '))
                match opcion:
                    case 1 :
                        os.system('cls')
                        punto_1()
                        os.system('pause')
                    case 3 :
                        os.system('cls')
                        punto_3()   
                        os.system('pause')
                    case 5 :
                        os.system('cls')
                        print("*Ejercicio repetido del punto 1*")
                        punto_1()    
                        os.system('pause')
                    case 7 :
                        os.system('cls')
                        punto_7()
                        os.system('pause')
                    case 9 :
                        os.system('cls')
                        print("*Ejercicio repetido del punto 7*") 
                        punto_7()
                        os.system('pause')
                    case 11:
                        os.system('cls')
                        punto_11()
                        os.system('pause')
                    case 13:
                        os.system('cls')
                        punto_13()
                        os.system('pause')
                    case 15:
                        os.system('cls')
                        punto_15()
                        os.system('pause') 
                    case 17:
                        os.system('cls')
                        punto_17()
                        os.system('pause')         
                    case 19:
                        os.system('cls')
                        punto_19()
                        os.system('pause')                  
                    case 0:
                        print('Regresando al menú anterior ')
                        break    
                    case other:
                        print('Ha digitado una opción invalida ')
                        os.system('pause')
            break
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause')


def menu_ejercicios_cadenas():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────MENU EJERCICIOS DE CADENAS──────────────┐")
                print("│ 1. Contar las veces que se repite un caracter      │")
                print("│ 2. Ordenar una cadena                              │")
                print("│ 3. Convertir una cadena a mayúsculas y minúsculas  │")
                print("│ 4. Formar 2 cadenas a partir de una                │")
                print("│ 5. Se tienen dos cadenas, formar una nueva         │")
                print("│ 6. Determinar cuántas palabras hay en un párrafo   │")
                print("│ 7. Reemplazar un carácter por otro                 │")
                print("│ 8. Reemplazar varios caracteres por otros          │")
                print("│ 9. Determinar cuál es el carácter que más se repite│")
                print("│─────────────────────────by. *Franklin Villota* ────│")
                print("│                                                    │")
                print("│ (0). Atrás                                         │")
                print("└────────────────────────────────────────────────────┘")
                opcion=int(input("Elija una opcion: "))
                match opcion:
                    case 1:
                        os.system('cls')
                        cadena_punto_1()
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        cadena_punto_2()
                        os.system('pause')
                    case 3:
                        os.system('cls')
                        cadena_punto_3()
                        os.system('pause')
                    case 4:
                        os.system('cls')
                        cadena_punto_4()
                        os.system('pause')
                    case 5:
                        os.system('cls')
                        cadena_punto_5()
                        os.system('pause')
                    case 6:
                        os.system('cls')
                        cadena_punto_6()
                        os.system('pause')
                    case 7:
                        os.system('cls')
                        cadena_punto_7()
                        os.system('pause')
                    case 8: 
                        os.system('cls')
                        cadena_punto_8()
                        os.system('pause')
                    case 9:
                        os.system('cls')
                        cadena_punto_9()
                        os.system('pause')
                    case 0:
                        print('Regresando al menú anterior ')
                        break   
                    case other:
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause')   

def menu_ejercicios_parcial_1_am():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌───MENU EJERCICIOS DEL PARCIAL 1 (AM)───┐")
                print("│ 1. Ejercicio 1                         │")
                print("│ 2. Ejercicio 2                         │")
                print("│ 3. Ejercicio 3                         │")
                print("│                                        │")
                print("│─────────────by. *Franklin Villota* ────│")
                print("│                                        │")
                print("│ (0). Atrás                             │")
                print("└────────────────────────────────────────┘")
                opcion=int(input('Elija la opcion: '))
                match opcion:
                    case 1:
                        os.system('cls')
                        punto_1_parcial_am()
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        punto_2_parcial_am()
                        os.system('pause')
                    case 3:
                        os.system('cls')
                        punto_3_parcial_am()
                        os.system('pause') 
                    case 0:
                        print('Regresando al menú anterior ')
                        break   
                    case other:
                        print('Ha digitado una opción invalida ')
                        os.system("pause") 
            break
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause')

def menu_ejercicios_parcial_2_pm():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────MENU EJERCICIOS DEL PARCIAL 1 (PM)──┐")
                print("│ 1. Ejercicio 1                         │")
                print("│ 2. Ejercicio 2                         │")
                print("│ 3. Ejercicio 3                         │")
                print("│                                        │")
                print("│─────────────by. *Franklin Villota* ────│")
                print("│                                        │")
                print("│ (0). Atrás                             |")
                print("└────────────────────────────────────────┘")
                opcion=int(input('Elija la opcion: '))
                match opcion:
                    case 1:
                        os.system('cls')
                        punto_1_parcial_pm()
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        punto_2_parcial_pm()
                        os.system('pause')
                    case 3:
                        os.system('cls')
                        punto_3_parcial_pm()
                        os.system('pause')
                    case 0:
                        print('Regresando al menú anterior ')
                        break   
                    case other:
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause')

    
def menu_ejercicios_diccionarios():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌──────MENU EJERCICIOS DE DICCIONARIOS─────┐")
                print("│ 1. Formar un diccionario a partir de una │")
                print("│    lista                                 │")
                print("│ 2. Formar 2 diccionarios con primos,     │")
                print("│    fibonaccis y su factorial, y pares    │")
                print("│    menores respectivamente               │")
                print("│ 3. A partir de una cadena formar 2       │")
                print("│    diccionarios                          │")
                print("│                                          │")
                print("│───────────────by. *Franklin Villota* ────│")
                print("│                                          │")
                print("│ (0). Atrás                               │")
                print("└──────────────────────────────────────────┘")
                opcion=int(input('Elija la opcion: '))
                match opcion:
                    case 1:
                        os.system('cls')
                        diccionario_punto_1()
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        diccionario_punto_2()
                        os.system('pause')    
                    case 3:
                        os.system('cls')
                        diccionario_punto_3()
                        os.system('pause')     
                    case 0:
                        print('Regresando al menú anterior ')
                        break   
                    case other:
                        print('Ha digitado una opción invalida ')
                        os.system("pause")  
            break
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause')

def menu_ejercicios_varios():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────MENU EJERCICIOS VARIOS────────┐")
                print("│ 1. Ejercicios con cadenas            │")
                print("│ 2. Ejercicios con diccionarios       │")
                print("│                                      │")
                print("│───────────by. *Franklin Villota* ────│")
                print("│                                      │")
                print("│ (0). Atrás                           │")
                print("└──────────────────────────────────────┘")
                opcion=int(input('Elija una opcion: '))
                match opcion:
                    case 1:
                        menu_ejercicios_cadenas()
                        os.system('pause')
                    case 2:
                        menu_ejercicios_diccionarios()    
                        os.system('pause')
                    case 0:
                        print('Regresando al menú anterior ')
                        break  
                    case other:
                        print('Ha digitado una opción invalida ')
                        os.system("pause")  
            break
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause')              


def menuPrincipal():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌───────────────MENU PRINCIPAL────────────────┐")
                print("│ 1. Ejercicios del nuevo taller              │")
                print("│ 2. Ejercicios varios                        │")
                print("│ 3. Parcial 1 (AM)                           │")
                print("│ 4. Parcial 1 (PM)                           │")
                print("│──────────────────by. *Franklin Villota* ────│")
                print("│                                             │")
                print("│ 0. Salir                                    │")
                print("└─────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))
                match opcion:
                    case 1 :
                        menu_taller()
                        os.system('pause')
                    case 2 :
                        menu_ejercicios_varios()
                        os.system('pause')
                    case 3: 
                        menu_ejercicios_parcial_1_am()   
                        os.system('pause')  
                    case 4:
                        menu_ejercicios_parcial_2_pm()
                        os.system('pause')                          
                    case 0 :
                        despedida()
                        break
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause')            

def despedida():
    os.system('cls')
    print("\n¡Gracias por utilizar este programa!")
    print("Espero que hayas logrado tus objetivos y que vuelvas pronto.")
    print("¡Hasta la próxima!")



def bienvenida():
    os.system('cls')
    print("¡Bienvenido al programa!")
    print("Este es un menú interactivo para realizar diversas tareas.")
    print("Espero que disfrutes de la experiencia.")
    print("¡Comencemos!\n")
    os.system("pause") 
    menuPrincipal()

bienvenida()