import sqlite3

con = sqlite3.connect("sqlite/app.db")

cursor = con.cursor() #objeto que hace de intermediario entre sqlite3 y nosotros para hacer consultas.

cursor.execute(
    """
    CREATE TABLE if not exists usuarios
    (id INTEGER primary key, nombre VARCHAR(30));
    """
)
con.commit()

con.close()

#IMPORTE:
# SIEMPRE SE TIENE QUE CERRAR LA CONEXION Y CONFIRMAR EL CON.COMMIT PARA QUE SE EJECUTE LA CONSULTA.