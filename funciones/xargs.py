# Argumentos posicionales variables
def suma(*numeros):
    resultado = 0
    for numero in numeros:
        resultado += numero
    print(resultado)


suma(1, 2)
suma(1, 2, 3, 5)
suma(1, 2, 3)
