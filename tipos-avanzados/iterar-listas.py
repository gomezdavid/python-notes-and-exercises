mascotas = ["toby", "marron", "tita", "kenny"]

for mascota in mascotas:
    print(mascota)

for mascota in enumerate(mascotas):
    print(mascota)

# ME DEVUELVE TUPLAS!!!! y se pueden acceder a el indice o el valor
# (0, 'toby')
# (1, 'marron')
# (2, 'tita')
# (3, 'kenny')
for mascota in enumerate(mascotas):
    print(mascota[0])
#    0
# 1
# 2
# 3

for mascota in enumerate(mascotas):
    print(mascota[1])

#     toby
# marron
# tita
# kenny

for indice, mascota in enumerate(mascotas):
    print(indice, mascota)
# 0 toby SOS PRO
# 1 marron
# 2 tita
# 3 kenny
