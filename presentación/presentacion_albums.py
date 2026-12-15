from auxiliares.entradas import pedir_id, pedir_texto
from negocio.negocio_albums import (
    get_albums, get_album_by_id, post_albums, update_album, delete_album
)
from presentación.comun import mostrar

campos = ['id', 'userId', 'title']


def datos_album():
    return {
        "userId": pedir_id("usuario", 10),
        "title": pedir_texto("Título: "),
    }


def obtener_albums():
    mostrar(get_albums(), campos)


def obtener_album_por_id():
    id = pedir_id("álbum", 100)
    mostrar(get_album_by_id(id), campos)


def crear_album():
    post_albums(datos_album())


def actualizar_album():
    id = pedir_id("álbum", 100)
    update_album(id, datos_album())


def eliminar_album():
    id = pedir_id("álbum", 100)
    delete_album(id)
