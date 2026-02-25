def division(n=0):
    if n == 0:
        raise ZeroDivisionError("No se puede dividir por cero maestro", f"{n}")
    return 5/n

try:
    division()
except ZeroDivisionError as e:
    print(e)
    
#Reglas: no se debe abusar ya que tiene costo de perfomance.