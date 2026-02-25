from usuarios.impuestos.utilidades import pagar_impuestos
import usuarios
#from usuarios import acciones (esta es otro forma)

print(dir(usuarios)) #Esto me da info de los paquetes que se estan usando en este archivo
# ['__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__',
#  '__path__', '__spec__', 'gestion', 'impuestos']

#y asi veo su informacion
print(usuarios.gestion.__name__)
print(usuarios.impuestos.__package__)
print(usuarios.gestion.__path__)
print(usuarios.impuestos.__file__)

# ['__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__path__', '__spec__', 'gestion', 'impuestos']
# usuarios.gestion --> NAME
# usuarios.impuestos --> PACKAGE
# ['c:\\Users\\gomez\\Desktop\\workspace\\python-course\\modulos\\usuarios'] --> PATH
# c:\Users\gomez\Desktop\workspace\python-course\modulos\usuarios\__init__.py --> FILE