from auxiliares.urls import users_url
from negocio.comun import solicitud


def get_users():
    return solicitud("GET", users_url)


def get_user_by_id(id):
    return solicitud("GET", f"{users_url}/{id}")


def post_users(datos):
    solicitud("POST", users_url, datos)


def update_user(id, datos):
    solicitud("PUT", f"{users_url}/{id}", datos)


def delete_user(id):
    solicitud("DELETE", f"{users_url}/{id}")
