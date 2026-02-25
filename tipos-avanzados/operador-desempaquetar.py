lista = [1, 2, 3]
print(*lista)
print(lista)

lista2 = [4, 5]

listacombinada = ["Hola", *lista, "chau", *lista2]
print(listacombinada)
print(*listacombinada)

# con diccionarios:
punto1 = {"x": 15}
punto2 = {"y": 2}

combineta = {**punto1, **punto2, "z": 4}
print(combineta)
