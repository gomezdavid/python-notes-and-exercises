class Animal:
    def comer(self):
        print("comiendo")

    def pasear(self):
        print("Paseando animal")


class Perro(Animal):  # Herencia
    def pasear(self):
        print("paseando perro ")

# Herencia multinivel


class Chanchito(Perro, Animal):
    def programar(self):
        print("Programando")

# Como podriamos hacer que perro no herede de animal(porque pinto) y que chanchito aun asi heredando
# de Perro poder acceder a comer()

# Si Animal tiene metodos parecidos o con el mismo nombre que en Perro, segun como los pongamos en
# la herencia de la clase sera el orden en que tomara un metodo, es decir,
# como primero esta perro toma el metodo de perro e ignora el de Animal

chanchito = Chanchito()
chanchito.pasear()