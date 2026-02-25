from pathlib import Path

# #Creando paths
# #Para windows.
# Path(r"C:\Archivos de Programa\Minecraft") #--> RUTA ABSOLUTA
# #Para linux
# Path("/usr/bin") #--> RUTA ABSOLUTA
# Path.home()
# Path("one/__init__.py") #RUTA RELATIVA

path = Path("hola-mundo/mi-archivo.py")
path.is_file()
path.is_dir()
path.exists()

print(
    path.name,
    path.stem,
    path.suffix,
    path.parent,
    path.absolute()
)