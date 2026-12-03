import textwrap
from controllers.post_controller import ver_publicaciones

def __init__():
  repetir = True
  while(repetir):
    opcion = menu()
    selector_vistas(opcion)
    if opcion == 5:
      repetir = False

def menu():
  mensaje = textwrap.dedent("""\
        =====================================
        Bienvenido al gestor de publicaciones
        =====================================
        1. Listar publicaciones
        2. Crear publicación
        3. actualizar publicación
        4. eliminar publicación
        5. Salir

        Elige una opción: """)

  opcion = input(mensaje)

  return opcion

def selector_vistas(opcion):
  match opcion:
    case "1":
      ver_publicaciones()
    case "2":
      print("Creando nueva publicación...")
      # llamar al método de crear
    case "3":
      print("Saliendo del gestor...")
    case "4":
      print("Saliendo del gestor...")
    case "5":
      print("Saliendo del gestor...")
    case _:
      print("Opción no válida. Intenta de nuevo.")

__init__()