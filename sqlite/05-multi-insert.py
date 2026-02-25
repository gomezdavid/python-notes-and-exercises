import sqlite3

with sqlite3.connect("sqlite/app.db") as con:
    cursor = con.cursor()
    usuarios = [
        (2, "Juansito Perez"),
        (3, "Lopez Pablito"),
    ]
    cursor.executemany(
        "insert into usuarios values(?, ?)", usuarios, 
         #ESTO SE HACE ASI PARA EVITAR SQL INJECTION
    )
