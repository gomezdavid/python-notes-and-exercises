from abc import ABC, abstractmethod


class Model(ABC):
    # tabla = False ESTE NO VA MAS

#Tampoco necesitamos el constructor, porque la clase ya es abstracta y definimos todo en las subclases.
    # def __init__(self):
    #     if not self.tabla:
    #         print("Error, tenes que definir una tabla") 

    @property
    @abstractmethod
    def tabla(self):
        pass

    @abstractmethod #Lo hago abstracto y tendre que redefinirlo en Usuario
    def guardar(self):
        print(f"Guardando {self.tabla} en BBDD")

    @classmethod
    def buscar_por_id(self, _id):
        print(f"Buscando por id {_id} en la tabla: {self.tabla}")


class Usuario(Model):
    tabla = "Usuario"
    
    def guardar(self):
        print("Guardando usuario")


usuario = Usuario()
usuario.guardar()
# un usuario no deberia ir a buscarse o buscar a alguien por ID, por eso usamos un decorador
# @classmethod para usar la Clase Usuario para hacer eso.
Usuario.buscar_por_id(123)
