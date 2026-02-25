class Coordenadas:
    def __init__(self, lat, lon):
        self.lat = lat
        self.lon = lon

    def __eq__(self, otro):
        return self.lat == otro.lat and self.lon == otro.lon

#aca estoy implementando el metodo para que entienda cuando le preguntan si no son iguales
#o sea si le pregunto uno != otro me tiene que saber decir si true o false de esta manera
    def __ne__(self, otro): 
        return self.lat != otro.lat or self.lon != otro.lon
    
    #hay otros metodos magicos que se pueden implementar
    #def __lt__ less than y poner la implementancion si alguno es menor que otro, el mayor no hace falta
    #porque python ya lo infiere, ya sabe como hacerlo.
    #tambien esta def __le__ less or equal o <=, si implementamos ese el >= python ya lo infiere.


coords = Coordenadas(45, 27)
coords2 = Coordenadas(45, 27)

# aca estoy preguntando si ambos son exactamente el mismo, o sea si se estan guardando en el mismo
# lugar de la memoria y eso me daria falso. pero si implemento el metodo magico eq definiendo 
#como quiero que se comparen en la igualdad, ahi si me da tru porque le di valores iguales
print(coords == coords2)


print(coords, coords2)
# si vemos nos muestra el espacio de memoria donde esta cada objeto coord.
# estan guardados en lugares distintos
# <__main__.Coordenadas object at 0x000001556b6a5880> <__main__.Coordenadas object at 0x000001556b6a5850>
