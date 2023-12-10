class Racional:
    def __init__(self,num,den):
        self.numerador=num
        self.denominador=den
    
    def suma_racional(self,num_2,den_2):
        numerador_1=self.numerador*den_2
        numerador_2=self.denominador*num_2
        denominador=self.denominador*den_2
        resultado_numerador=numerador_1+numerador_2
        return resultado_numerador,denominador

    def resta_racional(self,num_2,den_2):
        numerador_1=self.numerador*den_2
        numerador_2=self.denominador*num_2
        denominador=self.denominador*den_2
        resultado_numerador=numerador_1-numerador_2
        return resultado_numerador,denominador

    def multiplicaion_racionl(self,num_2,den_2):
        numerador=self.numerador*num_2
        denominador=self.denominador*den_2
        return numerador,denominador

    def division_racional(self,num_2,den_2):
        numerador=self.numerador*den_2
        denominador=self.denominador*num_2
        return numerador,denominador

    @staticmethod
    def mostrar(num,den):
        print(f""" RESULTADO: 
                   {num}
                  ─────        
                   {den}""")   



