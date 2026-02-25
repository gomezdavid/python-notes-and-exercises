saludo = "holis global"


def saludar():
    # esto tira error porque no reconoce la variable global, y dice que
    # primero tiene que estar definida
    # print(saludo)
    saludo = "pepep"


def saludo2():
    saludo = "pepe"  # esto directamente imprime pepe, no holis global.
    print(saludo)


def saludoGlobal():
    global saludo  # aca si va a usar la variable global, PERO ES MALA PRACTICA
    print(saludo)


saludar()
saludo2()
saludoGlobal()
