from auxiliares.urls import posts_url
from negocio.comun import solicitud


def get_posts():
    return solicitud("GET", posts_url)


def get_post_by_id(id):
    return solicitud("GET", f"{posts_url}/{id}")


def post_posts(datos):
    solicitud("POST", posts_url, datos)


def update_post(id, datos):
    solicitud("PUT", f"{posts_url}/{id}", datos)


def delete_post(id):
    solicitud("DELETE", f"{posts_url}/{id}")
