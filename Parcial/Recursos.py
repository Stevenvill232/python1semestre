class Recursos:
    numero_prestamos=0
    prestamos=[]
    def __init__(self,cod,nom, disponible=True):
        self.codigo=cod
        self.nombre=nom
        self.disponible = disponible

    