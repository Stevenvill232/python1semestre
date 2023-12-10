class Entero: 
    def __init__(self,ent):
        self.entero=ent

    def es_primo(self):
        c=1
        div=0
        while c<=self.entero:
            if self.entero % c == 0:
                div+=1
            c+=1
        if div==2:
            return True
        else:
            return False
    
    def es_fibonacci(self):
        a=0
        b=1
        t=0
        while t < self.entero:
            t=a+b
            a=b
            b=t

        if self.entero==t:
            return True
        else:
            return False 
    
    def factorial(self):
        c=self.entero
        factorial=1
        while c>0:
            factorial*=c
            c-=1
        return Entero.factorial

