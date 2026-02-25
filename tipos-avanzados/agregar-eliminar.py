mascotas = [
    "toby",
    "marron",
    "tita",
    "kenny"
]

mascotas.insert(1, "MELVIN")
# ['toby', 'MELVIN', 'marron', 'tita', 'kenny']
print(mascotas)

mascotas.append("juansito")  # lo agrega al final
mascotas.remove("tita")
mascotas.pop()  # elimina el ultimo
mascotas.pop(1)  # elimina a melvin
del mascotas[0]  # elimina a toby
mascotas.clear()  # elimina a todos
print(mascotas)
