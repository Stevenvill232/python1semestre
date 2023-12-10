import os
import Entero as E
import Lista as L
import Matriz as M
import random
import Racionales as R
###Funciones ingresos de datos
def leer_lista():
    while True:
        try:
            lista = []
            cantidad_datos = int(input("Cantidad de datos en la lista: "))
            for i in range(cantidad_datos):
                dato = random.randint(1, 11)  
                lista.append(dato)
            print("Lista generada automáticamente: ", lista)
            return lista
            break
        except ValueError:
            print("Has digitado algún carácter incorrecto, por favor inténtalo de nuevo")

def leer_matriz():
    while True:
        try:
            matriz = []
            filas = int(input("Cantidad de filas: "))
            columnas = int(input("Cantidad de columnas: "))
            for i in range(filas):
                fila = []
                for j in range(columnas):
                    dato = random.randint(1, 11)  
                    fila.append(dato)
                matriz.append(fila)

            print("Matriz generada automáticamente: ")
            for fila in matriz:
                print(fila)
            return matriz
            break
        except ValueError:
            print("Has digitado algún carácter incorrecto, por favor inténtalo de nuevo")
 
def leer_racional():
    while True:
        try:
            num_1=int(input("  numerador ──> "))
            print("               ───") 
            den_1=int(input("denominador ──> "))
            return num_1,den_1
            break
        except ValueError:
            print("Has digitado algún carácter incorrecto, por favor inténtalo de nuevo")


#### Tareas de clase Lista
def crear_lista_primos():
    ls=leer_lista()
    liste_1=L.Lista(ls)
    lista_primos=liste_1.lista_primos_lista()
    print("Lista con numeros primos: ",lista_primos)
    return lista_primos

def lista_primos_sin_repetir():
    ls=crear_lista_primos()
    liste_1=L.Lista(ls)
    lista_sin_repetir=liste_1.primos_sin_repetir()
    print("Lista de numeros primos sin repetir: ",lista_sin_repetir)
    return lista_sin_repetir

def lista_fibonaccis():
    ls=leer_lista()
    liste_1=L.Lista(ls)
    liste_fibonaccis=liste_1.lista_fibonaccis_lista()
    print("Lista de numeros fibonaccis: ",liste_fibonaccis)
    return liste_fibonaccis

def lista_fibonaccis_sin_repetir():
    lista_fibo=lista_fibonaccis()
    lista_fibo_l=L.Lista(lista_fibo)
    lista_sin_repetir=lista_fibo_l.fibonaccis_sin_repetir()
    print("Lista de fibonaccis sin repetir: ",lista_sin_repetir)
    return lista_sin_repetir

def  veces_de_numeros():
    ls=leer_lista()
    liste_1=L.Lista(ls)
    numero,veces=L.Lista.determinar_repeticiones_numero(liste_1)
    for i in range(len(numero)):
        print(f'Numero: {numero[i]},veces: {veces[i]}')
    return numero,veces    

def union_primos_listas():
    print("Datos en lista 1: ")
    lista_pri_1=crear_lista_primos()
    ob_lista_1=L.Lista(lista_pri_1)
    print("Datos en lista 2: ")
    lista_pri_2=crear_lista_primos()
    ob_lista_2=L.Lista(lista_pri_2)
    lista_union=ob_lista_1.union_dos_listas(ob_lista_2.lista) #En las uniones demosle a la lista 2 .lista
    print("Union de los primos de las dos listas: ",lista_union)
    return lista_union

def interseccion_primos_listas():
    print("Datos en lista 1: ")
    lista_1=crear_lista_primos()
    ob_lista_1=L.Lista(lista_1)
    print("Datos en lista 2: ")
    lista_2=crear_lista_primos()
    ob_lista_2=L.Lista(lista_2)
    interseccion=ob_lista_1.interseccion_dos_listas(ob_lista_2)
    print("Interseccion de los primos de las dos listas: ",interseccion)

def union_fibonaccis_listas():
    print("Datos en lista 1: ")
    lista_1=lista_fibonaccis()
    ob_lista_1=L.Lista(lista_1)
    print("Datos en lista 2: ")
    lista_2=lista_fibonaccis()
    ob_lista_2=L.Lista(lista_2)
    union=ob_lista_1.union_dos_listas(ob_lista_2.lista) # .lista siempree en la union
    print("Union de los fibonaccis de las dos listas: ",union)
    return union

def interseccion_fibonaccis_listas():
    print("Datos en lista 1: ")
    lista_fibos_1=lista_fibonaccis()
    ob_lista_1=L.Lista(lista_fibos_1)
    print("Datos en lista 2: ")
    lista_fibos_2=lista_fibonaccis()
    ob_lista_2=L.Lista(lista_fibos_2)
    interseccion_listas=ob_lista_1.interseccion_dos_listas(ob_lista_2) # Aqui no va .lista
    print("Interseccion de los fibonaccis de las 2 listas: ",interseccion_listas)
    return interseccion_listas
    
def lista_diccionario():
    ls=crear_lista_primos()
    lista_primos=L.Lista(ls)
    mostrar,veces=lista_primos.determinar_repeticiones_numero()
    diccionario=L.Lista.formar_diccionario(mostrar,veces)
    print("Diccionario con claves numeros primos y valores las veces que se repiten: ",diccionario )

#### Control menu clase lista
def menu_Lista():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌───────────────────────────────────MENU CLASE LISTA ─────────────────────────────────────┐")
                print("│ ((COL)= Crear Objeto Lista)                                                             │")
                print("│ 1. COL y determinar los numeros primos                                                  │")
                print("│ 2. COL y determinar los numeros primos sin repetir                                      │")
                print("│ 3. COL y determinar los numeros fibonaccis                                              │")
                print("│ 4. COL y determinar los numeros fibonaccis sin repetir                                  │")
                print("│ 5. COL y determinar cuantas veces se repite cada numero                                 │")
                print("│ 6. C2OL y determinar la union de los primos de las 2 listas                             │")
                print("│ 7. C2OL y determinar la interseccion de los primos de las 2 listas                      │")
                print("│ 8. C2OL y determinar la union de los fibonaccis de las 2 listas                         │")
                print("│ 9. C2OL y determinar la interseccion de los fibonaccis de las 2 listas                  │")
                print("│ 10. COL y crear un diccionario con los numeros primos como clave y sus veces como valor │")
                print("│                                                                                         │")
                print("│───────────────────────────────────────────by. *Franklin Villota* ───────────────────────│")
                print("│                                                                                         │")
                print("│ (0). Atrás                                                                              │")
                print("└─────────────────────────────────────────────────────────────────────────────────────────┘")
                opcion=int(input('Elija la opcion: '))
                match opcion:
                    case 1:
                        os.system('cls')
                        crear_lista_primos()
                        os.system('pause')
                    case 2:
                        os.system('cls')
                        lista_primos_sin_repetir()
                        os.system('pause')
                    case 3:
                        os.system('cls')
                        lista_fibonaccis()
                        os.system('pause')
                    case 4:
                        os.system('cls')
                        lista_fibonaccis_sin_repetir()
                        os.system('pause') 
                    case 5:
                        os.system('cls')
                        veces_de_numeros()
                        os.system('pause')    
                    case 6:
                        os.system('cls')
                        union_primos_listas()
                        os.system('pause')  
                    case 7:
                        os.system('cls')
                        interseccion_primos_listas()
                        os.system('pause')   
                    case 8:
                        os.system('cls')
                        union_fibonaccis_listas()
                        os.system('pause')       
                    case 9:
                        os.system('cls')
                        interseccion_fibonaccis_listas()
                        os.system('pause') 
                    case 10:
                        os.system('cls')
                        lista_diccionario()
                        os.system('pause')     
                    case 0:
                        print("Regresando al menu anterior")
                        break    
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause') 


### Tareas de clase matriz
def crear_matriz_primos():
    mt=leer_matriz()
    matriz_1=M.Matriz(mt)
    matriz_primos=matriz_1.lista_primos_matriz()
    print("Lista con numeros primos de la matriz: ",matriz_primos)
    return matriz_primos

def matriz_primos_sin_repetir():
    mt=crear_matriz_primos()
    lista=L.Lista(mt)
    matriz_sin_repetir=lista.primos_sin_repetir()
    print("Lista con numeros primos sin repetir: ",matriz_sin_repetir)
    return matriz_sin_repetir

def matriz_fibonaccis():
    mt=leer_matriz()
    lista_mt=M.Matriz(mt)
    lista_mt_fibonaccis=lista_mt.lista_fibonaccis_matriz()
    print("Lista de los fibonaccis de la matriz: ",lista_mt_fibonaccis)
    return lista_mt_fibonaccis

def matriz_fibonaccis_sin_repetir():
    mt_fibo=matriz_fibonaccis()
    l_f=L.Lista(mt_fibo)
    lista_fibo_sin_repetir=l_f.fibonaccis_sin_repetir()
    print("Lista de fibonaccis sin repetir de la matriz: ",lista_fibo_sin_repetir)
    return lista_fibo_sin_repetir

def veces_de_numeros_matriz():
    mt=leer_matriz() 
    ob_m=M.Matriz(mt) #creo el objeto matriz
    l_mt=ob_m.retorno_lista_matriz() #creo una lista para que no se procese una matriz
    lis_mt=L.Lista(l_mt)  #creo el objeto de la clase lista a partir de la anterior lista para tener asceso a sus funciones
    numero,veces=lis_mt.determinar_repeticiones_numero()
    for i in range(len(numero)):
        print(f'Numero: {numero[i]},veces: {veces[i]}')
    return numero,veces 

def union_primos_matriz():
    print("Datos en matriz 1: ")
    mt_1=crear_matriz_primos()
    lis_mt_1=L.Lista(mt_1)
    print("Datos en matriz 2: ")
    mt_2=crear_matriz_primos()
    lis_mt_2=L.Lista(mt_2)
    matriz_union=lis_mt_1.union_dos_listas(lis_mt_2.lista)
    print("Union de los primos de las dos matrices: ",matriz_union)
    return matriz_union

def interseccion_primos_matriz():
    print("Datos en matriz 1: ")
    mt_1=crear_matriz_primos()
    lis_mt_1=L.Lista(mt_1)
    print("Datos en matriz 2: ")
    mt_2=crear_matriz_primos()
    lis_mt_2=L.Lista(mt_2)
    matriz_interseccion=lis_mt_1.interseccion_dos_listas(lis_mt_2)
    print("Interseccion de los primos de las dos matrices: ",matriz_interseccion)
    return matriz_interseccion

def union_fibonaccis_matriz():
    print("Datos en matriz 1: ")
    mt_1=matriz_fibonaccis()
    lis_mt_1=L.Lista(mt_1)
    print("Datos en matriz 2: ")
    mt_2=matriz_fibonaccis()
    lis_mt_2=L.Lista(mt_2)
    matriz_union=lis_mt_1.union_dos_listas(lis_mt_2.lista)
    print("Union de los fibonaccis de las dos matriz: ",matriz_union)
    return matriz_union


def interseccion_fibonaccis_matriz():
    print("Datos en matriz 1: ")
    mt_1=matriz_fibonaccis()
    lis_mt_1=L.Lista(mt_1)
    print("Datos en matriz 2: ")
    mt_2=matriz_fibonaccis()
    lis_mt_2=L.Lista(mt_2)
    matriz_interseccion=lis_mt_1.interseccion_dos_listas(lis_mt_2)
    print("Interseccion de los fibonaccis de las dos matrices: ",matriz_interseccion)
    return matriz_interseccion

def matriz_diccionario():
    mt=crear_matriz_primos()
    l_mt=L.Lista(mt)
    mostrar,veces=l_mt.determinar_repeticiones_numero()
    diccionario=L.Lista.formar_diccionario(mostrar,veces)
    print("Diccionario con claves numeros primos y valores las veces que se repiten: ",diccionario )

### Control menu clase matriz
def menu_Matriz():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌───────────────────────────────────MENU CLASE MATRIZ ────────────────────────────────────┐")
                print("│ ((COM)= Crear Objeto Matriz)                                                            │")
                print("│ 1. COM y determinar los numeros primos                                                  │")
                print("│ 2. COM y determinar los numeros primos sin repetir                                      │")
                print("│ 3. COM y determinar los numeros fibonaccis                                              │")
                print("│ 4. COM y determinar los numeros fibonaccis sin repetir                                  │")
                print("│ 5. COM y determinar cuantas veces se repite cada numero                                 │")
                print("│ 6. C2OM y determinar la union de los primos de las 2 listas                             │")
                print("│ 7. C2OM y determinar la interseccion de los primos de las 2 listas                      │")
                print("│ 8. C2OM y determinar la union de los fibonaccis de las 2 listas                         │")
                print("│ 9. C2OM y determinar la interseccion de los fibonaccis de las 2 listas                  │")
                print("│ 10. COM y crear un diccionario con los numeros primos como clave y sus veces como valor │")
                print("│                                                                                         │")
                print("│───────────────────────────────────────────by. *Franklin Villota* ───────────────────────│")
                print("│                                                                                         │")
                print("│ (0). Atrás                                                                              │")
                print("└─────────────────────────────────────────────────────────────────────────────────────────┘") 
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))  
                match opcion:
                    case 1:
                        os.system('cls')
                        crear_matriz_primos()
                        os.system('pause')  
                    case 2:
                        os.system('cls')
                        matriz_primos_sin_repetir()
                        os.system('pause') 
                    case 3:
                        os.system('cls')
                        matriz_fibonaccis()
                        os.system('pause') 
                    case 4:
                        os.system('cls')
                        matriz_fibonaccis_sin_repetir()
                        os.system('pause') 
                    case 5:
                        os.system('cls')
                        veces_de_numeros_matriz()
                        os.system('pause')   
                    case 6:
                        os.system('cls')
                        union_primos_matriz()
                        os.system('pause')   
                    case 7:
                        os.system('cls')
                        interseccion_primos_matriz()
                        os.system('pause')   
                    case 8:
                        os.system('cls')
                        union_fibonaccis_matriz()
                        os.system('pause')
                    case 9:
                        os.system('cls')
                        interseccion_fibonaccis_matriz()
                        os.system('pause')   
                    case 10:
                        os.system('cls')
                        matriz_diccionario()
                        os.system('pause')              
                    case 0:
                        print("Regresando al menu anterior")
                        break    
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause')


### Tareas de clase Racional
def suma_racional():
    print("Ingrese primer numero racional: ")
    num_1,den_1=leer_racional()
    print("Ingrese segundo numero racional")
    num_2,den_2=leer_racional()
    racional_1=R.Racional(num_1,den_1)
    r_num,r_den=racional_1.suma_racional(num_2,den_2)
    R.Racional.mostrar(r_num,r_den)

def resta_racional():
    print("Ingrese primer numero racional: ")
    num_1,den_1=leer_racional()
    print("Ingrese segundo numero racional")
    num_2,den_2=leer_racional()
    racional_1=R.Racional(num_1,den_1)
    r_num,r_den=racional_1.resta_racional(num_2,den_2)
    R.Racional.mostrar(r_num,r_den)

def multiplicacion_racional():
    print("Ingrese primer numero racional: ")
    num_1,den_1=leer_racional()
    print("Ingrese segundo numero racional")
    num_2,den_2=leer_racional()
    racional_1=R.Racional(num_1,den_1)
    r_num,r_den=racional_1.multiplicaion_racionl(num_2,den_2)
    R.Racional.mostrar(r_num,r_den)

def division_racional():
    print("Ingrese primer numero racional: ")
    num_1,den_1=leer_racional()
    print("Ingrese segundo numero racional")
    num_2,den_2=leer_racional()
    racional_1=R.Racional(num_1,den_1)
    r_num,r_den=racional_1.division_racional(num_2,den_2)
    R.Racional.mostrar(r_num,r_den)


### Control menu clase Racional
def menu_Racional():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌──────MENU CLASE RACIONAL ────────┐")
                print("│  1. Suma de racionales           │")
                print("│  2. Resta de racionales          │")
                print("│  3. Multiplicacion de racionales │")
                print("│  4. Division de racionales       │")
                print("│───────by. *Franklin Villota* ────│")
                print("│                                  │")
                print("│ 0. Salir                         │")
                print("└──────────────────────────────────┘")  
                opcion=int(input("Elija una opción: "))
                match opcion:
                    case 1:
                        os.system('cls')
                        suma_racional()
                        os.system('pause')
                    case 2 :
                        os.system('cls')
                        resta_racional()
                        os.system('pause')
                    case 3:
                        os.system('cls')
                        multiplicacion_racional()
                        os.system('pause')
                    case 4:
                        os.system('cls')
                        division_racional()
                        os.system('pause')    
                    case 0:
                        print("Regresando al menu anterior")
                        break
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause') 
            

def menu_principal():
    while True:
        try:
            while True:
                os.system('cls')
                print("┌────────────MENU PRINCIPAL (POO)─────────────┐")
                print("│ 1. Calse Lista                              │")
                print("│ 2. Clase Matriz                             │")
                print("│ 3. Clase Entero                             │")
                print("│ 4. Clase Racional                           │")
                print("│ 5. Ejercicios no realizados en casa         │")
                print("│──────────────────by. *Franklin Villota* ────│")
                print("│                                             │")
                print("│ 0. Salir                                    │")
                print("└─────────────────────────────────────────────┘")   
                # ingresar una opcion
                opcion =int(input('Elija una opción: '))
                match opcion:
                    case 1:
                        menu_Lista()
                        os.system('pause')
                    case 2 :
                        menu_Matriz()
                        os.system('pause')
                    case 3:
                        menu_Entero()
                        os.system('pause')
                    case 4:
                        menu_Racional()    
                        os.system('pause')
                    case 5:
                        menu_ejercicios_varios()
                        os.system('pause')
                    case 0:
                        print("Fin de menu")
                        break
                    case other: 
                        print('Ha digitado una opción invalida ')
                        os.system("pause")
            break                
        except ValueError:
            print("Error al seleccionar una opcion, intentalo de nuevo")
            os.system('pause') 



def main():
    menu_principal()

if __name__=='__main__':
    main()


