from abc import ABC, abstractmethod

class Model(ABC):
    @abstractmethod
    def guardar(self):
        pass
    
class Usuario(Model):
    def guardar(self):
        print("Guardando en BBDD")
    
#Las sesiones son lo que le permite a un servidor identificar cuando un usuario se esta conectando y tambien
#a quien pertence cada una de las peticiones que el user esta realizando

class Sesion(Model):
    def guardar(self):
        print("Guardando en archivo")
        
def guardar(entidades): #POLIMORFISMO
    for entidad in entidades:
        entidad.guardar()
    
usuario = Usuario()
usuario.guardar()

sesion = Sesion()
sesion.guardar()

guardar([sesion, usuario])

