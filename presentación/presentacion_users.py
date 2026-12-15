from auxiliares.entradas import pedir_id, pedir_texto, pedir_email, pedir_coordenada
from negocio.negocio_users import (
    get_users, get_user_by_id, post_users, update_user, delete_user
)
from presentación.comun import mostrar

campos = ['id', 'name', 'username', 'email', 'address', 'phone', 'website', 'company']


def datos_user():
    return {
        "name": pedir_texto("Nombre: "),
        "username": pedir_texto("Usuario: "),
        "email": pedir_email(),
        "address": {
            "street": pedir_texto("Calle: "),
            "suite": pedir_texto("Número o departamento: "),
            "city": pedir_texto("Ciudad: "),
            "zipcode": pedir_texto("Código postal: "),
            "geo": {
                "lat": pedir_coordenada("Latitud", 90),
                "lng": pedir_coordenada("Longitud", 180),
            },
        },
        "phone": pedir_texto("Teléfono: "),
        "website": pedir_texto("Sitio web: "),
        "company": {
            "name": pedir_texto("Empresa: "),
            "catchPhrase": pedir_texto("Eslogan: "),
            "bs": pedir_texto("Actividad: "),
        },
    }


def obtener_users():
    mostrar(get_users(), campos)


def obtener_user_por_id():
    id = pedir_id("usuario", 10)
    mostrar(get_user_by_id(id), campos)


def crear_user():
    post_users(datos_user())


def actualizar_user():
    id = pedir_id("usuario", 10)
    update_user(id, datos_user())


def eliminar_user():
    id = pedir_id("usuario", 10)
    delete_user(id)
