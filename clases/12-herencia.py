class Animal:
    def comer(self):
        print("comiendo")


class Perro(Animal): #Herencia
    def pasear(self):
        print("paseando") 

#Hereda de Perro que ya Heredo de Animal, entonces hereda todos los metodos de Perro y Animal
#Herencia multinivel, no hacer mas de 2 niveles o veces.
class Chanchito(Perro): 
    def programar(self):
        print("Programando")
            
    
perro = Perro()
perro.comer()

chanchito = Chanchito()
chanchito.pasear()

