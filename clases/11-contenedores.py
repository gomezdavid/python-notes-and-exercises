# Objetos dentro de otros objetos.
# Objetivo: agregar productos dentro de una categoria.

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"Producto: {self.nombre} - Precio: {self.precio}"


class Categoria:
    productos = []

    def __init__(self, nombre, productos):
        self.nombre = nombre
        self.productos = productos

    def agregar(self, producto):
        self.productos.append(producto)

    def imprimir(self):
        for producto in self.productos:
            print(producto)


kayak = Producto("Kayak", 200)
bici = Producto("Bici", 300)
surfboard = Producto("surfboard", 55000)
deportes = Categoria("Deportes", [kayak, bici])
deportes.agregar(surfboard)
deportes.imprimir()
