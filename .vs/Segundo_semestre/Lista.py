import Entero as E
#from Entero import es_fibonacci
class Lista:
    cantidad_listas = 0
    
    def __init__(self, ls):
        self.lista = ls
    
    def lista_primos_lista(self):
        lista_primos_liste = []
        for i in range(len(self.lista)):
            dato= E.Entero(self.lista[i])
            if dato.es_primo():
                lista_primos_liste.append(self.lista[i])
        return lista_primos_liste

    def retorno_lista(self):
        lista=[]
        for i in range(len(self.lista)):
            lista.append(self.lista[i])
        return lista        
    
    def lista_fibonaccis_lista(self):
        lista_fibonaccis_liste = []
        for i in range(len(self.lista)):
            dato= E.Entero(self.lista[i])
            if dato.es_fibonacci():
                lista_fibonaccis_liste.append(self.lista[i])
        return  lista_fibonaccis_liste

    def __str__(self):
        return(f'{self.lista}')    

    def determinar_repeticiones_numero(self):
        lista_numeros = []
        lista_numeros_contados = []
        for i in range(len(self.lista)):
            dato_actual = self.lista[i]
            if dato_actual not in lista_numeros:
                lista_numeros.append(dato_actual) 
                lista_numeros_contados.append(1)
            else:
                lista_numeros_contados[lista_numeros.index(dato_actual)] += 1
        return lista_numeros, lista_numeros_contados

    def fibonaccis_sin_repetir(self):
        conjunto = set(self.lista)
        lista_sin_repetir = list(conjunto)
        return lista_sin_repetir

    def primos_sin_repetir(self):
        conjunto = set(self.lista)
        lista_sin_repetir = list(conjunto)
        return lista_sin_repetir

    def union_dos_listas(self, lista_2):
        lista_union = self.lista + lista_2 #En las uniones demosle a la lista 2 (.lista) a la hora de usar esta def
        return lista_union

    def interseccion_dos_listas(self, otra_lista):
        set_1 = set(self.lista) 
        set_2 = set(otra_lista.lista)  
        interseccion = set_1.intersection(set_2)
        lista_interseccion = list(interseccion)
        return lista_interseccion

    @staticmethod
    def formar_diccionario(lc, lv):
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
