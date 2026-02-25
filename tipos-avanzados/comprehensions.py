usuarios = [
    ["pepe", 4],
    ["JORGE", 1],
    ["JUAN", 2]
]

# VAMOS A QUEERE SOLO LOS NOMBRES DE LOS USUARIOS
nombres = []
for usuario in usuarios:
    nombres.append(usuario[0])  # ['pepe', 'JORGE', 'JUAN']

print(nombres)

# MAS ELEGANTE CON COMPREHENSIONS:
# FORMA --> nombres = [expression for item in items]
#BASICAMENTE ES UN MAP
nombres = [usuario[0] for usuario in usuarios]  # ['pepe', 'JORGE', 'JUAN']
print(nombres)

# FILTER
# guardalo en la lista solo si el id es mayor a 2
nombres = [usuario for usuario in usuarios if usuario[1] > 2] #[['pepe', 4]]
print(nombres)

#OTRAS COMPREHENSIONS
# Basic
squares = [x**2 for x in range(10)]

# With condition
evens = [x for x in range(20) if x % 2 == 0]

# Nested
matrix = [[i*j for j in range(3)] for i in range(3)]

# Dictionary comprehension
word_lengths = {word: len(word) for word in ["hello", "world"]}

# Set comprehension
unique_lengths = {len(word) for word in ["who", "what", "why"]}

# Generator expression
sum_squares = sum(x**2 for x in range(1000))

#FILTER Y MAP CON COMPREHENSION Y LAMBDAS
square = lambda x: x**2
result = square(5)  # 25

# With map and filter
numbers = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))