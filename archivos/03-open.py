from io import open

# Escritura(aca vamos a escribir dentro de los archivos)

# texto = "Hola Mundo"

# archivo = open("archivos/hola-mundo.txt", "w")
# archivo.write(texto)
# archivo.close()

# lectura
# archivo = open("archivos/hola-mundo.txt", "r")
# texto = archivo.read()
# archivo.close()
# print(texto)

# lectura como lista
# archivo = open("archivos/hola-mundo.txt", "r")
# texto = archivo.readlines()
# archivo.close()
# print(texto)

# metodos magicos que contiene la funcion de open
# with cierra automaticamente los archivos al final de usarlo
# __enter__ se ejecuta al abrir el archivo
# __exit__ se ejecuta cuando se termina de ejecutar dentro del bloque with
# with open("archivos/hola-mundo.txt", "r") as archivo:
#     print(archivo.readlines())  # ejecuta todo de una
#     # ponemos el puntero de nuevo al principio para que muestre la forma de abajo
#     archivo.seek(0)
#     for linea in archivo:
#         print(linea)


#agregar
# archivo = open("archivos/hola-mundo.txt", "a+")
# archivo.write("hola!!1")
# archivo.close()

#lectura y escritura
with open("archivos/hola-mundo.txt", "r+") as archivo:
    texto = archivo.readlines()
    archivo.seek(0)
    texto[0] = "David tomo el control de este archivo"
    archivo.writelines(texto)