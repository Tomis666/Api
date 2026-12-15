def pedir_id(nombre, maximo):
    while True:
        try:
            valor = int(input(f"ID de {nombre} (1-{maximo}): "))
            if 1 <= valor <= maximo:
                return valor
        except ValueError:
            pass
        print("ID no válido.")


def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print("El campo no puede estar vacío.")


def pedir_email():
    while True:
        correo = pedir_texto("Correo: ")
        if correo.count("@") == 1:
            nombre, dominio = correo.split("@")
            if nombre and "." in dominio and " " not in correo:
                return correo
        print("Correo no válido.")


def pedir_url(mensaje):
    while True:
        url = pedir_texto(mensaje)
        if url.startswith(("http://", "https://")) and "." in url.split("://", 1)[1] and " " not in url:
            return url
        print("Ingrese una URL http o https válida.")


def pedir_booleano():
    while True:
        respuesta = input("¿Completada? (s/n): ").strip().lower()
        if respuesta == "s":
            return True
        if respuesta == "n":
            return False
        print("Escriba s o n.")


def pedir_coordenada(nombre, limite):
    while True:
        valor = pedir_texto(f"{nombre}: ")
        try:
            if -limite <= float(valor) <= limite:
                return valor
        except ValueError:
            pass
        print("Coordenada no válida.")
