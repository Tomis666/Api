from auxiliares.urls import comments_url
from negocio.comun import solicitud


def get_comments():
    return solicitud("GET", comments_url)


def get_comment_by_id(id):
    return solicitud("GET", f"{comments_url}/{id}")


def post_comments(datos):
    solicitud("POST", comments_url, datos)


def update_comment(id, datos):
    solicitud("PUT", f"{comments_url}/{id}", datos)


def delete_comment(id):
    solicitud("DELETE", f"{comments_url}/{id}")
