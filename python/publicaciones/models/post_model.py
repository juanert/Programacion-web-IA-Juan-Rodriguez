from mysql.connector import Error
from config.database import obtener_conexion

def listar_publicaciones(pagina=1, por_pagina=10):
  conexion = obtener_conexion()
  if not conexion:
    print("⚠️ No se pudo establecer conexión con MySQL.")
    return [], 0

  offset = (pagina - 1) * por_pagina
  try:
    cursor = conexion.cursor(dictionary=True)

    # Total de registros para calcular páginas
    cursor.execute("SELECT COUNT(*) AS total FROM wp8o_posts")
    total = cursor.fetchone()["total"]

    # Consulta paginada
    cursor.execute(
      "SELECT ID, post_title FROM wp8o_posts ORDER BY ID DESC LIMIT %s OFFSET %s",
      (por_pagina, offset)
    )
    return cursor.fetchall(), total
  except Error as e:
    print("❌ Error SQL:", e)
    return [], 0
  finally:
    cursor.close()
    conexion.close()