# Importa date para trabajar con fechas actuales
# y timedelta para realizar operaciones con fechas (sumar o restar dias)
from datetime import date, timedelta

# Importa pytest para crear y ejecutar pruebas automatizadas
import pytest

# Importa SimpleUploadedFile para crear archivos que simulan
# documentos o imagenes cargadas por un usuario durante las pruebas
from django.core.files.uploadedfile import SimpleUploadedFile

# Importa el modelo Noticia de la aplicacion noticias
from noticias.models import Noticia


# Funcion que crea una imagen de prueba en memoria
# Recibe un nombre de archivo y utiliza uno predeterminado si no se proporciona
def imagen_prueba(nombre="foto_test.jpg"):

    # Contiene los datos binarios de una imagen GIF de 1x1 pixel
    contenido = (
        b"\x47\x49\x46\x38\x39\x61\x01\x00\x01\x00\x80\x00\x00"
        b"\xff\xff\xff\x00\x00\x00\x21\xf9\x04\x01\x00\x00\x00"
        b"\x00\x2c\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02"
        b"\x44\x01\x00\x3b"
    )

    # Crea un archivo simulado con el nombre, contenido y tipo de imagen indicados
    return SimpleUploadedFile(nombre, contenido, content_type="image/gif")


# Fixture que crea una noticia ubicada en Cali para utilizarla en las pruebas
@pytest.fixture
def noticia_cali(db):

    # Registra una noticia en la base de datos con sus respectivos datos
    return Noticia.objects.create(
        titulo="Feria de empleo tecnologico en Cali",
        fecha_ocurrencia=date.today(),  # Asigna la fecha actual
        lugar="Cali",
        descripcion="Jornada de convocatorias para aprendices de software.",
        imagen=imagen_prueba("cali.gif"),  # Adjunta una imagen de prueba
    )


# Fixture que crea una noticia ubicada en Palmira para utilizarla en las pruebas
@pytest.fixture
def noticia_palmira(db):

    # Registra una noticia en la base de datos con sus respectivos datos
    return Noticia.objects.create(
        titulo="Apertura de nuevo laboratorio en Palmira",
        fecha_ocurrencia=date.today() - timedelta(days=15),  # Resta 15 dias a la fecha actual
        lugar="Palmira",
        descripcion="Equipos nuevos para practicas de redes y desarrollo.",
        imagen=imagen_prueba("palmira.gif"),  # Adjunta una imagen de prueba
    )


# Fixture que crea un usuario normal para realizar pruebas de autenticacion
@pytest.fixture
def usuario_normal(django_user_model):

    # Crea un usuario con nombre, correo y contraseña
    return django_user_model.objects.create_user(
        username="aprendiz_sena",
        email="aprendiz@correo.example",
        password="ClavePrueba2026",
    )


# Fixture que prepara un cliente autenticado para realizar pruebas
@pytest.fixture
def cliente_logueado(client, usuario_normal):

    # Inicia sesion con el usuario creado anteriormente
    client.force_login(usuario_normal)

    # Devuelve el cliente con la sesion iniciada para utilizarlo en las pruebas
    return client