from prettytable import PrettyTable


def mostrar(registros, campos):
    """Muestra uno o varios registros con los campos del recurso."""
    if registros is None:
        return
    if not registros:
        print("No hay registros.")
        return
    if isinstance(registros, dict):
        registros = [registros]

    tabla = PrettyTable()
    tabla.field_names = campos
    tabla.max_width = {campo: 35 for campo in campos}

    for registro in registros:
        tabla.add_row([registro.get(campo, "") for campo in campos])

    print(tabla)
