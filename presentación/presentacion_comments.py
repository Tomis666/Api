from auxiliares.entradas import pedir_id, pedir_texto, pedir_email
from negocio.negocio_comments import (
    get_comments, get_comment_by_id, post_comments, update_comment, delete_comment
)
from presentación.comun import mostrar

campos = ['id', 'postId', 'name', 'email', 'body']


def datos_comment():
    return {
        "postId": pedir_id("publicación", 100),
        "name": pedir_texto("Nombre: "),
        "email": pedir_email(),
        "body": pedir_texto("Contenido: "),
    }


def obtener_comments():
    mostrar(get_comments(), campos)


def obtener_comment_por_id():
    id = pedir_id("comentario", 500)
    mostrar(get_comment_by_id(id), campos)


def crear_comment():
    post_comments(datos_comment())


def actualizar_comment():
    id = pedir_id("comentario", 500)
    update_comment(id, datos_comment())


def eliminar_comment():
    id = pedir_id("comentario", 500)
    delete_comment(id)
