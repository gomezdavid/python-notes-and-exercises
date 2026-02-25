import sqlite3

with sqlite3.connect("sqlite/app.db") as con:
    cursor = con.cursor()
    cursor.execute(
        """
        CREATE TABLE if not exists usuarios
        (id INTEGER primary key, nombre VARCHAR(30));
        """
    )

#NO HACE FALTA CERRAR LA CON PORQUE CON WITH SE EJECUTA __EXIT__ Y SI NO EXISTE NINGUN ERROR
#TAMBIEN LLAMA A COMMIT, FANTASTICO UNA MARAVILLA