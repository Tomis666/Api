"""Punto de entrada """

from presentación import menu_principal


if __name__ == "__main__":
    try:
        menu_principal()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma finalizado.")
