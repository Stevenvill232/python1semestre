import Entero as E
import random
class Matriz:
    cantidad_matrices=0
    def __init__(self,mt):
        self.matriz=mt

    def lista_primos_matriz(self):
        lista_primos_matrice=[]
        for i in range(len(self.matriz)):
            for j in range(len(self.matriz[i])):
                dato=E.Entero(self.matriz[i][j])
                if dato.es_primo():
                    lista_primos_matrice.append(self.matriz[i][j])
        return lista_primos_matrice 

    def retorno_lista_matriz(self):
        lista=[]
        for i in range(len(self.matriz)):
            for j in range(len(self.matriz[i])):
                lista.append(self.matriz[i][j])
        return lista               

    def lista_fibonaccis_matriz(self):
        lista_fibonaccis_matrice=[]
        for i in range(len(self.matriz)):
            for j in range(len(self.matriz[i])):
                dato= E.Entero(self.matriz[i][j])
                if dato.es_fibonacci():
                    lista_fibonaccis_matrice.append(self.matriz[i][j])
        
        return lista_fibonaccis_matrice

    def mostrar_matriz(self):
        for fila in self.matriz:
            print(fila) 



