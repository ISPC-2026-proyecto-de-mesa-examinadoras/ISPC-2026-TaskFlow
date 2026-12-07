# 🔧 TaskFlow - Gestión simple de tareas

### Código Maestro - Programador Web - Primer Cuatrimestre 2026

## 🧾 Descripción del Proyecto

**TaskFlow** es una aplicación web desarrollada para la empresa ficticia TaskFlow, que necesita un sistema simple de gestión de tareas.

El equipo necesita ver qué hay que hacer, saber si una tarea está pendiente o completada y poder registrar una nueva sin perder el dato. TaskFlow propone una plataforma web donde el listado y el alta viven en la misma aplicación: el navegador muestra las tareas y cada registro queda guardado en la base de datos.

De esta manera, la plataforma busca ordenar el trabajo del equipo en un solo lugar, con una pantalla clara para consultar el listado y un formulario para cargar tareas de cualquier tema.

## 🚀 Tecnologías utilizadas

- Frontend: Angular + Bootstrap
- Backend: Django + Django Rest Framework
- Base de datos: MySQL
- Control de versiones: Git y GitHub

## 🏗️ Arquitectura

TaskFlow utiliza una arquitectura cliente-servidor:

- Frontend desarrollado en Angular.
- Backend desarrollado en Django REST Framework.
- Comunicación mediante APIs REST.
- Persistencia de datos en MySQL.

## ⚙️ Instrucciones de instalación

### Backend (Django + DRF)

1. Ingresar a la carpeta:
cd Backend

2. Crear entorno virtual:
python -m venv mi_app

3. Activar entorno:
mi_app\Scripts\activate

4. Instalar dependencias:
pip install -r requirements.txt

5. Crear base de datos MySQL
CREATE DATABASE taskflow_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

6. Configurar variables de entorno:
Crear archivo .env basado en .env.example

- DB_NAME=taskflow_db
- DB_USER=root
- DB_PASSWORD=
- DB_HOST=127.0.0.1
- DB_PORT=3306

7. Ejecutar migraciones:
python manage.py migrate

8. Levantar servidor:
python manage.py runserver

La migración crea la tabla tareas_tarea y carga tres tareas de ejemplo.

Además, las migraciones crean la tabla de perfiles (`tienda_perfil`) si no existe y cargan las cuentas de prueba (kevin, ana, lucas y maria) con su perfil. Si alguna de esas cuentas ya existe, no se le cambia la contraseña.

9. Endpoints de prueba:

- http://127.0.0.1:8000/api/tareas/
- http://127.0.0.1:8000/api/registro/
- http://127.0.0.1:8000/api/login/
- http://127.0.0.1:8000/api/usuarios/

### Frontend (Angular)

1. Ir a la carpeta:
cd Frontend/app

2. Instalar dependencias:
npm install

3. Ejecutar proyecto:
npx ng serve

4. Abrir en navegador:
http://127.0.0.1:4200

Si npm install falla con UNABLE_TO_VERIFY_LEAF_SIGNATURE, repetirlo así: npm install --strict-ssl=false.

## ▶️ Uso básico

1. El usuario accede a la página principal.
2. Puede registrarse mediante el formulario de registro.
3. Puede iniciar sesión utilizando sus credenciales.
4. El sistema valida las credenciales contra la base de datos.
5. Puede ver el listado de tareas y el estado de cada una.
6. Puede registrar una tarea nueva. El alta queda guardada y vuelve a aparecer en el listado.

Cuentas de prueba: kevin / taskflow123 (administrador), ana / ana123, lucas / lucas123 y maria / maria123.

## 🌿 Flujo de Trabajo

El proyecto se trabaja de forma individual con una estrategia basada en Git Flow:

- main: versión estable entregable.
- release: rama de preparación para entregas y validaciones.
- develop: rama de integración continua.
- feature/nombre-funcionalidad: desarrollo de cada funcionalidad.
- Pull Request hacia develop para integrar el cambio.
- Una vez validada la funcionalidad, develop se integra en release y posteriormente en main.

## 👥 Integrante

| Integrante | Rol |
|------------|------|
| Kevin Cristofer Lorea Tannfeld | Developer |
