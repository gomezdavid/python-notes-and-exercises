def numero_mas_grande(lista):
    auxiliar = 0
    for i in lista:
        if i > auxiliar:
            auxiliar = i
    print("El numero mas grande de la lista es: ", auxiliar)


def numero_mas_chico(lista):
    auxiliar = lista[0]
    for i in lista:
        if i < auxiliar:
            auxiliar = i
    print("El numero mas chico de la lista es: ", auxiliar)


def lista_invertida(lista):
    lista_aux = []
    tamanio = len(lista)
    for i in range(tamanio - 1, -1, -1):  # Desde último hasta 0
        lista_aux.append(lista[i])
    print("Lista invertida sin usar reverse(): ", lista_aux)


def eliminar_duplicados(lista):
    lista_aux = []
    elemento_aux = lista[0]
    for i in lista:
        if i not in lista_aux:
            lista_aux.append(i)
    print("Lista sin duplicados: ", lista_aux)


def pares_impares(lista):
    lista_pares = []
    lista_impares = []
    for i in lista:
        if i % 2 == 0:
            lista_pares.append(i)
        else:
            lista_impares.append(i)
    print("Los elementos pares de la lista son: ", lista_pares)
    print("Los elementos impares de la lista son: ", lista_impares)

# Solucion con slices


def rotar_derecha(lista, n):
    if (n > len(lista)):
        raise RotacionInvalidaError(
            "El numero de elementos que quiere rotar es mayor a la cantidad de elementos de la lista")
    lista_rotada = lista[-n:] + lista[:-n]
    print("Lista rotada: ", lista_rotada)


class RotacionInvalidaError(Exception):
    pass


lista2 = [1, 2, 3, 4, 5]
lista = [5, 6, 7, 2, 4, 8, 45, 7, 8, 56, 56, 82, 44, 102, 2, 6, 7]
numero_mas_grande(lista)
numero_mas_chico(lista)
lista_invertida(lista)
eliminar_duplicados(lista)
pares_impares(lista)
rotar_derecha(lista2, 2)
print(min(lista))
print(max(lista))
