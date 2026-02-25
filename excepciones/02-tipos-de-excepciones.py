try:
    num1 = int(input("Ingresa un numero capo: "))
    #asd
except ValueError as e: #aca solo manejamos el valueError
    print("Ingrese un valor que corresponda")
except NameError as e:
    print("Ocurrio un error") #aca manejamos de manera elegante el error de texto 'asd'
