# LIFO LAST IN FIRST OUT
# ACA SOLAMENTE USAMOS LISTA CON POP Y APPEND PARA QUE FUNCIONE COMO PILA, NO HAY ESTRUCTUCRA ESPECIAL
# COMO SI LA HAY PARA LAS COLAS

pila = []
pila.append(1)
pila.append(2)
pila.append(3)
ultimoElemento = pila.pop()
pila.pop()
pila.pop()

# para preguntrar si la pila esta vacia
if not pila:
    print("la pila esta vacia")
