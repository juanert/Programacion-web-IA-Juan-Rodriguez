from models.post_model import listar_publicaciones
from views.post_view import mostrar_tabla_publicaciones

def ver_publicaciones():
    publicaciones = listar_publicaciones()
    mostrar_tabla_publicaciones(publicaciones)