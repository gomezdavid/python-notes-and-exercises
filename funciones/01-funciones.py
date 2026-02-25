def hola(nombre, apellido="argento"):
    print(f"Hola {nombre} {apellido}")


hola("pepe")
# Como vemos aca podemos elegir no mandar el argumento del apellido y este toma el valor
# por defecto que esta definido en el parametro apellido de la funcion

# tambien podemos pasarlos en orden distitno, si ese es el caso tenemos que decirle cual es cual
#esto se llama argumentos nombrados
hola(apellido="hernandez", nombre="pepe")

