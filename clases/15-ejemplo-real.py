class Model():
    tabla = False
    
    def __init__(self):
        if not self.tabla:
            print("Error, tenes que definir una tabla")
            
    def guardar(self):
        print(f"Guardando {self.tabla} en BBDD")
    
    @classmethod
    def buscar_por_id(self, _id):
        print(f"Buscando por id {_id} en la tabla: {self.tabla}")
        
    
class Usuario(Model):
    tabla = "Usuario"
    
usuario = Usuario()
usuario.guardar()
#un usuario no deberia ir a buscarse o buscar a alguien por ID, por eso usamos un decorador
#@classmethod para usar la Clase Usuario para hacer eso.
Usuario.buscar_por_id(123)