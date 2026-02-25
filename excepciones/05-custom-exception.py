# Tiene que heredar de otra clase de error, tambien podemos pasarle ZeroDivisionError
class MiError(Exception):
    "Esta clase es para representar mi error"

    def __init__(self, mensaje, codigo):
        self.mensaje = mensaje
        self.codigo = codigo

    def __str__(self):
        return f"{self.mensaje} - {self.codigo}"


def division(n=0):
    if n == 0:
        raise MiError("No se puede dividir por cero maestro", 805)
    return 5/n


try:
    division()
except MiError as e:
    print(e)  # Tambien podemos ahora hacer e.codigo y asi vemos que codigo de error tiro

# Reglas: no se debe abusar ya que tiene costo de perfomance.
