try:
    num1 = int(input("Ingresa un numero capo: "))
except Exception as e:  # asi manejo todas las excepciones
    print("Ocurrio un error")
else:
    # si no ocurren errores se muestra, sino, no.
    print("No ocurrio ningun error")
finally:
    print("este finally se ejecuta siempre")
