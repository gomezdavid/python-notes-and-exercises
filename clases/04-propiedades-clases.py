class Perro:

    patas = 4

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def ladrar(self):
        print(f"{self.nombre} dice: Guaf!")


toby = Perro("Toby", 7)
print(toby.nombre)
toby.ladrar()

# defini la propiedad patas para todas las instancias de perro, que es patas = 4
Perro.patas = 3  # aca cambie el valor para todas las instancias
toby.patas = 5  # aca cambie el valor de patas solo para toby, las demas instancias sera patas=4
print(toby.patas)
