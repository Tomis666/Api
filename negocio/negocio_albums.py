from auxiliares.urls import albums_url
from negocio.comun import solicitud


def get_albums():
    return solicitud("GET", albums_url)


def get_album_by_id(id):
    return solicitud("GET", f"{albums_url}/{id}")


def post_albums(datos):
    solicitud("POST", albums_url, datos)


def update_album(id, datos):
    solicitud("PUT", f"{albums_url}/{id}", datos)


def delete_album(id):
    solicitud("DELETE", f"{albums_url}/{id}")
