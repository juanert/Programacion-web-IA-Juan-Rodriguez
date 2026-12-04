def mostrar_tabla_publicaciones(publicaciones, pagina, total_paginas):
  print(f"\n--- Publicaciones (Página {pagina} de {total_paginas}) ---")
  if not publicaciones:
    print("No hay publicaciones registradas todavía.")
  else:
      for post in publicaciones:
          print(f"ID: {post['ID']} | Título: {post['post_title']}")
