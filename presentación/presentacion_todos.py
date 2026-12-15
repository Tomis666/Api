from auxiliares.entradas import pedir_id, pedir_texto, pedir_booleano
from negocio.negocio_todos import (
    get_todos, get_todo_by_id, post_todos, update_todo, delete_todo
)
from presentación.comun import mostrar

campos = ['id', 'userId', 'title', 'completed']


def datos_todo():
    return {
        "userId": pedir_id("usuario", 10),
        "title": pedir_texto("Título: "),
        "completed": pedir_booleano(),
    }


def obtener_todos():
    mostrar(get_todos(), campos)


def obtener_todo_por_id():
    id = pedir_id("tarea", 200)
    mostrar(get_todo_by_id(id), campos)


def crear_todo():
    post_todos(datos_todo())


def actualizar_todo():
    id = pedir_id("tarea", 200)
    update_todo(id, datos_todo())


def eliminar_todo():
    id = pedir_id("tarea", 200)
    delete_todo(id)
