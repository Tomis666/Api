# Evaluación 04 - JSONPlaceholder

Programa de consola en Python que utiliza una API de prueba. Basado en el código entregado por el profesor.

## Ejecutar

En la terminal, dentro de la carpeta del proyecto:

```bash
python -m pip install -r requirements.txt
python main.py
```

## Funciones

Los seis recursos (posts, comments, albums, photos, todos y users) permiten:

1. GET: ver todos los registros.
2. GET por ID: ver un registro.
3. POST: crear.
4. PUT: actualizar.
5. DELETE: eliminar.
6. Volver al menú principal.

Se validan los IDs y las entradas básicas. La API simula POST, PUT y DELETE: los cambios no se almacenan realmente. No ingreses datos personales reales.

Los datos de GET aparecen en tablas. En users se incluyen los diccionarios de dirección, coordenadas y empresa. En todos, la respuesta s/n se convierte en un booleano.

## Organización

- **auxiliares:** URLs, opciones y validación de entradas.
- **negocio:** solicitudes HTTP de los seis recursos.
- **presentación:** menús, datos ingresados y resultados.
- **main.py:** inicia la aplicación.

## Comprobar

Prueba las cinco operaciones de cada recurso con datos ficticios. Usa el ID 1 para los registros existentes y comprueba que se rechacen números fuera de rango. La opción 6 permite regresar y la opción 7 del menú principal permite salir.

## Entregar en GitHub

Crea un repositorio nuevo y vacío en GitHub, por ejemplo Evaluacion04_API. Desde la carpeta del proyecto, ejecuta:

```bash
git init
git add .
git commit -m "Evaluación 04 API JSONPlaceholder"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/Evaluacion04_API.git
git push -u origin main
```

Cambia TU_USUARIO por tu usuario de GitHub y usa la URL real de tu repositorio. También puedes subir el contenido de la carpeta descomprimida mediante la opción de subir archivos en GitHub.

Comprueba que el profesor pueda acceder al repositorio. Entrega su enlace en la evaluación.
