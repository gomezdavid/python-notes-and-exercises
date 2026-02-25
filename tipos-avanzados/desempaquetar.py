numeros = [1, 2, 3]

# MALISIMO RE NOOOB
# primero = [0]
# segundo = [1]
# tercero = [3]

# ASI ES DE PRO
primero, segundo, tercero = numeros
print(primero, segundo, tercero)

# si quiero solo el primero seria:
primero, *otros = numeros
print(primero, otros)

primero, segundo, *otros = numeros
primero, *otros, ultimo = numeros
