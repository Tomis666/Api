from auxiliares.entradas import pedir_id, pedir_texto
from negocio.negocio_posts import (
    get_posts, get_post_by_id, post_posts, update_post, delete_post
)
from presentación.comun import mostrar

campos = ['id', 'userId', 'title', 'body']


def datos_post():
    return {
        "userId": pedir_id("usuario", 10),
        "title": pedir_texto("Título: "),
        "body": pedir_texto("Contenido: "),
    }


def obtener_posts():
    mostrar(get_posts(), campos)


def obtener_post_por_id():
    id = pedir_id("publicación", 100)
    mostrar(get_post_by_id(id), campos)


def crear_post():
    post_posts(datos_post())


def actualizar_post():
    id = pedir_id("publicación", 100)
    update_post(id, datos_post())


def eliminar_post():
    id = pedir_id("publicación", 100)
    delete_post(id)
