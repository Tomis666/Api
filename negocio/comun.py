import requests


def solicitud(metodo, url, datos=None):
    """Envía una solicitud a la API y comprueba su código HTTP."""
    try:
        if datos is None:
            respuesta = requests.request(metodo, url, timeout=15)
        else:
            respuesta = requests.request(metodo, url, json=datos, timeout=15)

        if 200 <= respuesta.status_code < 300:
            if metodo == "GET":
                if respuesta.content:
                    return respuesta.json()
                print("No hay datos.")
                return None
            print(f"Operación realizada con éxito (HTTP {respuesta.status_code}).")
            if respuesta.content:
                print(respuesta.text)
        else:
            print(f"Error HTTP {respuesta.status_code}")
    except requests.exceptions.RequestException:
        print("Error al conectar con la API o leer su respuesta.")
    except ValueError:
        print("La respuesta no contiene JSON válido.")

    return None
