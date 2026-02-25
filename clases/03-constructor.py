class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def ladrar(self):
        print(f"{self.nombre} dice: Guaf!")


toby = Perro("Toby", 7)
print(toby.nombre)
toby.ladrar()

# El constructor es una func que podemos definir en cada clase y se ejecutara siempre que
# creemos una nueva instancia

# self es una palabra reservada que se utiliza para referenciar las instancias de las clases
# toby vendria siendo self, si creo otra y la ejecuto self valdria la otra instancia.
# son referencias a instancias
