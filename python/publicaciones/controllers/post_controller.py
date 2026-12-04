import math
from models.post_model import listar_publicaciones
from views.post_view import mostrar_tabla_publicaciones

def ver_publicaciones(por_pagina=10):
    pagina = 1

    while True:
        publicaciones, total = listar_publicaciones(pagina, por_pagina)
        total_paginas = max(1, math.ceil(total / por_pagina))

        mostrar_tabla_publicaciones(publicaciones, pagina, total_paginas)

        opcion = input("\n[S] Siguiente | [A] Anterior | [Q] Salir: ").strip().lower()

        if opcion == "s" and pagina < total_paginas:
            pagina += 1
        elif opcion == "a" and pagina > 1:
            pagina -= 1
        elif opcion == "q":
            break
        else:
            print("Opción no válida o límite de páginas alcanzado.")