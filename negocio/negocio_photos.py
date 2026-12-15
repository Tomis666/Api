from auxiliares.urls import photos_url
from negocio.comun import solicitud


def get_photos():
    return solicitud("GET", photos_url)


def get_photo_by_id(id):
    return solicitud("GET", f"{photos_url}/{id}")


def post_photos(datos):
    solicitud("POST", photos_url, datos)


def update_photo(id, datos):
    solicitud("PUT", f"{photos_url}/{id}", datos)


def delete_photo(id):
    solicitud("DELETE", f"{photos_url}/{id}")
