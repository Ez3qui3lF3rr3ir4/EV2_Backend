# Proyecto Django

Este proyecto está desarrollado con Django, un framework web en Python.
A continuación se detallan los pasos para clonar el repositorio, instalar las dependencias y ejecutar el servidor local.

------------------------------------------------------------
REQUISITOS PREVIOS

Antes de comenzar, asegúrate de tener instalado:

- Python 3.10+
- Git
- pip
- (Opcional) Virtualenv

------------------------------------------------------------
CLONAR EL REPOSITORIO

git clone https://github.com/usuario/nombre-del-repo.git
cd nombre-del-repo

------------------------------------------------------------
CREAR Y ACTIVAR ENTORNO VIRTUAL

En Windows:
python -m venv venv
venv\Scripts\activate

En Linux/Mac:
python3 -m venv venv
source venv/bin/activate

------------------------------------------------------------
INSTALAR DEPENDENCIAS

pip install -r requirements.txt

------------------------------------------------------------
MIGRAR LA BASE DE DATOS

python manage.py migrate

------------------------------------------------------------
CREAR UN SUPERUSUARIO (opcional)

python manage.py createsuperuser

------------------------------------------------------------
EJECUTAR EL SERVIDOR

python manage.py runserver

Luego abre en tu navegador:
http://127.0.0.1:8000/

------------------------------------------------------------
VARIABLES DE ENTORNO (opcional)

Si el proyecto usa variables de entorno (.env), crea un archivo .env en la raíz y agrega:

SECRET_KEY=tu_clave_secreta
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3

Proyecto mantenido por Tu Nombre
GitHub: https://github.com/tuusuario
