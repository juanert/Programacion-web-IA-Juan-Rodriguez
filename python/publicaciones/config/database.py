import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()

def obtener_conexion():
  try:
    conexion = mysql.connector.connect(
      host= os.getenv("HOST", "localhost"),
      port=int(os.getenv("PORT", 3306)),
      user=os.getenv("USER"),
      password=os.getenv("PASSWORD"),
      database=os.getenv("DATABASE")
    )

    if conexion.is_connected():
      cursor = conexion.cursor()
      cursor.execute("SELECT DATABASE();")
      base_activa = cursor.fetchone()
      print("Conectado a:", base_activa[0])
    return conexion
  except Error as e:
    print("Error al conectar a MySQL:", e)
    return None