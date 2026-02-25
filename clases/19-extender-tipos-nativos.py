# formas de instanciar una lista
# lista = []
# lista = list([1, 2, 3])

# lista.append(4)
# lista.insert(0, 0)

# print(lista)

#Como hacerlo extendiendo tipos nativos.
class Lista(list):
    def prepend(self, item):
        self.insert(0, item)

lista = Lista([1,2,3])
lista.append(4)
lista.prepend(0)

#Tambien se podria hacer con string numeros u otros tipos