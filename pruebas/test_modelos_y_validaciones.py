# Importa herramientas para trabajar con fechas
from datetime import date, timedelta

# Importa pytest para las pruebas
import pytest

# Permite validar los datos del modelo
from django.core.exceptions import ValidationError

# Importa el modelo de noticias
from noticias.models import Noticia

# Importa la configuracion del administrador de noticias
from noticias.admin import NoticiaAdmin

# Permite crear un sitio de administracion para las pruebas
from django.contrib.admin.sites import AdminSite

# Importa la funcion que crea imagenes de prueba
from conftest import imagen_prueba


# Verifica que la noticia se muestre correctamente como texto
@pytest.mark.django_db
def test_str_de_noticia(noticia_cali):
    esperado = f"{noticia_cali.titulo} ({noticia_cali.fecha_ocurrencia})"
    assert str(noticia_cali) == esperado


# Verifica que las noticias aparezcan de la mas reciente a la mas antigua
@pytest.mark.django_db
def test_orden_por_defecto_mas_reciente_primero(noticia_cali, noticia_palmira):
    lista = list(Noticia.objects.all())
    assert lista[0] == noticia_cali
    assert lista[1] == noticia_palmira


# Prueba diferentes fechas para verificar el estado de la noticia
@pytest.mark.parametrize(
    "dias_atras, texto_esperado",
    [
        (0, "Reciente"),
        (6, "Reciente"),
        (8, "Archivo"),
        (30, "Archivo"),
    ],
    ids=["hoy", "hace 6 dias", "hace 8 dias", "hace un mes"],
)
@pytest.mark.django_db
def test_badge_reciente_en_admin(dias_atras, texto_esperado):

    # Crea el administrador de noticias para la prueba
    admin_noticia = NoticiaAdmin(Noticia, AdminSite())

    # Crea una noticia con la fecha indicada
    noticia = Noticia(
        titulo="Prueba fecha",
        fecha_ocurrencia=date.today() - timedelta(days=dias_atras),
        lugar="Cali",
        descripcion="Texto de prueba",
    )

    # Obtiene el resultado de la etiqueta
    resultado = admin_noticia.badge_reciente(noticia)

    # Comprueba que muestre el texto esperado
    assert texto_esperado in str(resultado)


# Prueba los campos vacios y los textos demasiado largos
@pytest.mark.parametrize(
    "campo_malo",
    [
        {"titulo": ""},
        {"lugar": ""},
        {"descripcion": ""},
        {"titulo": "x" * 205},  # Supera el limite de 200 caracteres
    ],
    ids=["sin titulo", "sin lugar", "sin descripcion", "titulo muy largo"],
)
@pytest.mark.django_db
def test_validacion_campos_obligatorios_y_longitud(campo_malo):

    # Define los datos iniciales de la noticia
    datos = {
        "titulo": "Titulo valido",
        "fecha_ocurrencia": date.today(),
        "lugar": "Cali",
        "descripcion": "Descripcion valida",
        "imagen": imagen_prueba(),
    }

    # Reemplaza el campo que se quiere probar
    datos.update(campo_malo)

    # Crea la noticia con los datos de prueba
    noticia = Noticia(**datos)

    # Verifica que los datos incorrectos generen un error
    with pytest.raises(ValidationError):
        noticia.full_clean()