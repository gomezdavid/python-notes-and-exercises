from collections import deque
# FIFO FIRST IN FIRST OUT
cola = deque([1, 2])
cola.append(3)
print(cola)
cola.popleft()
cola.popleft()
cola.popleft()
print(cola)

if not cola:  # --> ESTO RESPOINDE A VALOR LISTA VACIA[] O FALSY
    print("La cola esta vacia")


# RECORDEMOS QUE LOS QUE EVALUAN EN FALSY SON:
# LISTA VACIA []
# STRING VACIO ""
# Y EL 0
