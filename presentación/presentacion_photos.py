from auxiliares.entradas import pedir_id, pedir_texto, pedir_url
from negocio.negocio_photos import (
    get_photos, get_photo_by_id, post_photos, update_photo, delete_photo
)
from presentación.comun import mostrar

campos = ['id', 'albumId', 'title', 'url', 'thumbnailUrl']


def datos_photo():
    return {
        "albumId": pedir_id("álbum", 100),
        "title": pedir_texto("Título: "),
        "url": pedir_url("URL: "),
        "thumbnailUrl": pedir_url("URL de miniatura: "),
    }


def obtener_photos():
    mostrar(get_photos(), campos)


def obtener_photo_por_id():
    id = pedir_id("foto", 5000)
    mostrar(get_photo_by_id(id), campos)


def crear_photo():
    post_photos(datos_photo())


def actualizar_photo():
    id = pedir_id("foto", 5000)
    update_photo(id, datos_photo())


def eliminar_photo():
    id = pedir_id("foto", 5000)
    delete_photo(id)
