class Perro:
    def __init__(self, nombre, edad):  # constructor: Metodo que se ejecuta cuanod se crea el objeto perro
        self.nombre = nombre
        self.edad = edad

    def __del__(self): #Metodo magico que se ejecuta como esta mas abajo al eliminar un objeto.
        print(f"Chao Perro :( {self.nombre}")

    def __str__(self):
        return f"Clase Perro: f{self.nombre}"

    def habla(self):
        print(f"{self.nombre} dice: Guau!")


perro = Perro("Toby", 10)
del perro 
