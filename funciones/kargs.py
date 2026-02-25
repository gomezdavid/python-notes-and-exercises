# keywords argumentos, basicamente como podemos empaquetar todos los parametros en uno solo
def get_product(**datos):
    print(datos)
    print(datos["id"], datos["name"])


# de esta forma le puedo pasar los argumentos que quiera pero siempre con nombre.
get_product(id=23, name="iphone", desc="esto es el iphone 15 pro max")

# salida:
# --->{'id': 23, 'name': 'iphone', 'desc': 'esto es el iphone 15 pro max'}
# --->23 iphone
