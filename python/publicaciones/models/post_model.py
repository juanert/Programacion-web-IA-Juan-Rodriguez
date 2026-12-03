from config.database import obtener_conexion

def listar_publicaciones():
  conexion = obtener_conexion()
  if not conexion:
    print("⚠️ No se pudo establecer conexión con MySQL.")
    return []
  try:
    cursor = conexion.cursor(dictionary=True)
    cursor.execute(
      "SELECT * FROM wp8o_posts ORDER BY ID DESC LIMIT 10"
    )
    return cursor.fetchall()
  except Error as e:
    print("❌ Error SQL:", e)
    return []
  finally:
    cursor.close()
    conexion.close()