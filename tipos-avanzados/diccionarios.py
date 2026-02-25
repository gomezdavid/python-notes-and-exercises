# Creating Dictionaries
empty = {}
pet = {"name": "Leo", "age": 42}

# Dictionary Operations
pet["sound"] = "Purr!"   # Add key and value
pet["age"] = 7           # Update value
age = pet.get("age", 0)  # Get with default
del pet["sound"]         # Delete key
pet.pop("age")           # Remove and return

# Dictionary Methods
pet = {"name": "Frieda", "sound": "Bark!"}
pet.keys()         # dict_keys(['name', 'sound'])
pet.values()       # dict_values(['Frieda', 'Bark!'])
pet.items()        # dict_items([('name', 'Frieda'), ('sound', 'Bark!')])

for valor in pet.items():
    print(valor)

print(pet.items())

for llave, valor in pet.items():
    print(llave, valor)

# uso real

usuarios = [
    {"id": 1, "nombre": "tita"},
    {"id": 2, "nombre": "kenny"},
    {"id": 3, "nombre": "toby"},
    {"id": 4, "nombre": "marron"}
]

for usuario in usuarios:
    print(usuario["nombre"])
# tita
# kenny
# toby
# marron
