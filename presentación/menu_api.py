from auxiliares.menus import grupos
import presentación.presentacion_posts as posts
import presentación.presentacion_comments as comments
import presentación.presentacion_albums as albums
import presentación.presentacion_photos as photos
import presentación.presentacion_todos as todos
import presentación.presentacion_users as users

acciones = {
    "posts": [posts.obtener_posts, posts.obtener_post_por_id, posts.crear_post, posts.actualizar_post, posts.eliminar_post],
    "comments": [comments.obtener_comments, comments.obtener_comment_por_id, comments.crear_comment, comments.actualizar_comment, comments.eliminar_comment],
    "albums": [albums.obtener_albums, albums.obtener_album_por_id, albums.crear_album, albums.actualizar_album, albums.eliminar_album],
    "photos": [photos.obtener_photos, photos.obtener_photo_por_id, photos.crear_photo, photos.actualizar_photo, photos.eliminar_photo],
    "todos": [todos.obtener_todos, todos.obtener_todo_por_id, todos.crear_todo, todos.actualizar_todo, todos.eliminar_todo],
    "users": [users.obtener_users, users.obtener_user_por_id, users.crear_user, users.actualizar_user, users.eliminar_user],
}


def menu_operaciones(grupo):
    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        print("1. GET (todos)")
        print("2. GET por ID")
        print("3. POST")
        print("4. PUT")
        print("5. DELETE")
        print("6. Volver")
        opcion = input("Seleccione: ").strip()

        if opcion == "6":
            break
        elif opcion in ("1", "2", "3", "4", "5"):
            acciones[grupo][int(opcion) - 1]()
        else:
            print("Opción no válida.")


def menu_principal():
    print("API JSONPlaceholder (los cambios son simulados)")
    while True:
        print("\n=== Menú principal ===")
        for numero, grupo in grupos.items():
            print(f"{numero}. {grupo}")
        print("7. Salir")
        opcion = input("Seleccione: ").strip()

        if opcion == "7":
            print("Programa finalizado.")
            break
        elif opcion in grupos:
            menu_operaciones(grupos[opcion])
        else:
            print("Opción no válida.")
