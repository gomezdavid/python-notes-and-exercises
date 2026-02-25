tweet = ""
while tweet != "salir":
    tweet = input()
    if tweet == "":
        print("No se puede imprimir un tweet vacio")
    elif len(tweet) > 20:
        print("El tweet supera los 20 caracteres")
    else:
        print("Su tweet ha sido publicado")
