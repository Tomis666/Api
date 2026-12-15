from auxiliares.urls import todos_url
from negocio.comun import solicitud


def get_todos():
    return solicitud("GET", todos_url)


def get_todo_by_id(id):
    return solicitud("GET", f"{todos_url}/{id}")


def post_todos(datos):
    solicitud("POST", todos_url, datos)


def update_todo(id, datos):
    solicitud("PUT", f"{todos_url}/{id}", datos)


def delete_todo(id):
    solicitud("DELETE", f"{todos_url}/{id}")
