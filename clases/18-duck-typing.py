class Model():
    def guardar(self):
        pass
    
class Usuario():
    def guardar(self):
        print("Guardando en BBDD")
    
#Las sesiones son lo que le permite a un servidor identificar cuando un usuario se esta conectando y tambien
#a quien pertence cada una de las peticiones que el user esta realizando

class Sesion():
    def guardar(self):
        print("Guardando en archivo")
        
def guardar(entidades): #DUCK TYPING, no chequea tipos, mientras sea el tipo que queremos que sea, no hay problema.
    for entidad in entidades:
        entidad.guardar()
        
usuario = Usuario()
sesion = Sesion()

guardar([sesion, usuario])