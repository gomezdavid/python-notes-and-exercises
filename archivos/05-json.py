import json
from pathlib import Path

# escribir JSON
# productos = [
#     {"id": "1", "nombre": "surfboard" },
#     {"id": "2", "nombre": "skate" },
#     {"id": "3", "nombre": "bike" },
# ]

# data = json.dumps(productos)
# print(data)

# Path("archivos/productos.json").write_text(data)


# leer JSON
data = Path("archivos/productos.json").read_text(encoding="utf-8")

productos = json.loads(data)
print(productos)

#modificar JSON
productos[0]["name"] = "Juansito"
Path("archivos/productos.json").write_text(json.dumps(productos))