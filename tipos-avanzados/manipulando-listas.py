mascotas = ["toby", "marron", "tita", "kenny"]
print(mascotas[0])
mascotas[0] = "jack"
print(mascotas)
print(mascotas[2:])  # imprimi desde la posicion 2 de la lista --> tita y kenny
# aca dice, como no hay en la pos -1 empiezo desde el ultimo y sigo para la izq
print(mascotas[-1])
# imprimi el primero, salta uno, imprime, salta uno, imprime. imprime posiciones pares
print(mascotas[::2])
# che desde el primer elemento dame 2, toma default 0 si no le pones nada
print(mascotas[:2])  # --> jack y marron
print(mascotas[0:2])  # es lo mismo que el de arriba

print(mascotas[0:1:2])  # no entendi este creo que lo explico distinto abajo

numeros = list(range(1, 21))
print(numeros)
print(numeros[1::2])  # imprime los pares
print(numeros[::2])  # imprime los impares
# |
# |
# v
# OUTPUTS
# [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
# [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
# [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]