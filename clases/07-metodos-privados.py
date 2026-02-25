class Perro:

    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.edad = edad

    def ladrar(self):
        print(f"{self.__nombre}Guaf!")

    # Podemos definir getters y setters si hacemos la propiedad privada
    #tambiense pueden hacer metodos privados con __
    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    @classmethod
    def factory(cls):
        return cls("davisito", 4)


perro1 = Perro.factory()
perro1.ladrar()
# esto da un error, no puedo acceder a propiedas privadas. rompe encapsulamiento
#print(perro1.__nombre) 
#se podria acceder usando lo siguiente:(MALA PRACTICA NO HACER)
print(perro1.__dict__)
print(perro1._Perro__nombre)