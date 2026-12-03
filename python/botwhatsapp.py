import pywhatkit as w
import time

id_grupo = "JbNhRB4orZTJxvQWyEPhfk"
texto = "Hola grupo, este mensaje lo envia Python"
hora_envio = 18
minuto_envio = 37
contactos = [
  {"nombre":"alexander", "numero":"+584129640847"},
  {"nombre":"sebastian", "numero":"+584146074359"}
]

for contacto in contactos:
  mensaje = f"¡Hola {contacto['nombre']}! Este es un mensaje automatizado"
  w.sendwhatmsg_instantly(contacto["numero"],mensaje,30,True)
  time.sleep(20)


#pywhatkit.sendwhatmsg_to_group(id_grupo,texto,hora_envio,minuto_envio,40,True)