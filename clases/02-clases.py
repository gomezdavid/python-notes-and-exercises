class Perro:
    def ladrar(self):
        print("Guaf!")


toby = Perro()
print(type(toby))
toby.ladrar()
print(isinstance(toby, Perro))
