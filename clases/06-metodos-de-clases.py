class Perro:

    patas = 4

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    @classmethod
    def ladrar(cls):
        print("Guaf!")

    @classmethod
    def factory(cls):
        return cls("davisito", 4)

# eso que defini arriba es un factory method, lo que hace es que crea instancias de la clase
# perro con esos valores que le asigne, esto sirve por ejemplo para decir que esa funcion o metodo
# responde a la clase.

# ladrar por ejemplo, ahora es un metodo propio de la clase Perro


# ahora con el factory method puedo hacer esto
perro3 = Perro.factory()
print(perro3.edad, perro3.nombre)
