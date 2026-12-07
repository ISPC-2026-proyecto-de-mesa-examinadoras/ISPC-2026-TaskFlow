# Cómo estructurar la gestión de TaskFlow

Respuesta de la parte de Desarrollo de Software, con la misma forma de trabajo de la cursada (Scrum y Git Flow).

## Equipo y roles

- **Product Owner:** define qué tiene que hacer TaskFlow (listar y registrar tareas) y prioriza el tablero.
- **Scrum Master:** cuida el ritmo del sprint y saca impedimentos (por ejemplo, que la API y la página no se hablen).
- **Developers:** uno puede tomar el backend (modelo, serializer, vista) y otro el frontend (servicio y pantalla). En un equipo chico una misma persona puede cubrir más de un rol.

## Tablero

Un tablero con columnas Por hacer, En curso y Hecho. Historias de este proyecto:

1. Corregir el modelo `Tarea` y la tabla `tareas_tarea`.
2. Dejar el endpoint `GET/POST /api/tareas/` funcionando.
3. Mostrar el listado en Angular.
4. Permitir crear una tarea desde la página.

Cada historia se estima en el planning y se cierra cuando se puede demostrar en el navegador.

## Sprints

Sprint corto (1 semana) con planning, trabajo diario, review y retrospectiva. La review muestra la página corriendo: las 3 tareas de ejemplo y una tarea nueva creada desde el formulario.

## Ramas (Git Flow)

- `main`: versión estable que se entrega. Después de mandar el repo, no se modifica.
- `develop`: integración de lo que ya está probado.
- `feature/nombre`: una rama por historia (por ejemplo `feature/listado-tareas` y `feature/alta-tarea`).
- Pull request de la feature hacia `develop`. Cuando el sprint cierra, `develop` pasa a `main`.

## Definición de listo

Una historia está lista cuando la API responde bien, la página muestra el resultado y otra persona puede explicar el cambio en el código.
