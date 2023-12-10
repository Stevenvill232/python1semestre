from abc import ABC, abstractclassmethod
class Figura(ABC):
    @abstractclassmethod
    def area(self):
        pass
    @abstractclassmethod
    def perimetro(self):
        pass

class Triangulo(Figura):
    def __init__(self,l1,l2,l3,bas,alt):
        self.lado_1=l1
        self.lado_2=l2
        self.lado_3=l3
        self.base=bas
        self.altura=alt

    def area(self):
        return self.base * self.altura
    
    def perimetro(self):
        return self.lado_1 + self.lado_2 + self.lado_3


class Cuadrado(Figura):
    def __init__(self,lado):
        self.lado=lado
    
    def area(self):
        return self.lado * lado
    
    def perimetro(self):
        return self.lado ** 2
    
class cirulo(Figura):
    def __init__(self,radio):
        self.radio=radio
    
    def area(self):
        return 3.1416 * self.radio **2
    
    def perimetro(self):
        return 2 * 3.1416 * self.radio
    
t1=Triangulo(5,4,3,23,8)
print('Area= ',t1.area())
