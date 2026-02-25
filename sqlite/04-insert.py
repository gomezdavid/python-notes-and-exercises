import sqlite3

with sqlite3.connect("sqlite/app.db") as con:
    cursor = con.cursor()
    cursor.execute(
        "insert into usuarios values(?, ?)",
        (1, "Hola mundo"), #ESTO SE HACE ASI PARA EVITAR SQL INJECTION
    )
