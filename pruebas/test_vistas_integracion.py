# Importa pytest para las pruebas
import pytest

# Permite acceder a las rutas del proyecto
from django.urls import reverse


# Verifica que la pagina de inicio cargue correctamente
def test_pagina_inicio_carga_bien(client, noticia_cali, noticia_palmira):
    respuesta = client.get(reverse("inicio"))
    contenido = respuesta.content.decode()

    # Comprueba que la pagina cargue y muestre las noticias
    assert respuesta.status_code == 200
    assert noticia_cali.titulo in contenido
    assert noticia_palmira.titulo in contenido


# Prueba la busqueda de noticias con diferentes palabras
@pytest.mark.parametrize(
    "palabra, debe_salir, no_debe_salir",
    [
        ("empleo", "Feria de empleo tecnologico en Cali", "Apertura de nuevo laboratorio en Palmira"),
        ("laboratorio", "Apertura de nuevo laboratorio en Palmira", "Feria de empleo tecnologico en Cali"),
        ("redes", "Apertura de nuevo laboratorio en Palmira", "Feria de empleo tecnologico en Cali"),
    ],
    ids=["buscar por titulo", "buscar por palabra clave", "buscar en descripcion"],
)
def test_busqueda_noticias_por_texto(client, noticia_cali, noticia_palmira, palabra, debe_salir, no_debe_salir):

    # Realiza la busqueda con la palabra indicada
    respuesta = client.get(reverse("inicio"), {"q": palabra})
    contenido = respuesta.content.decode()

    # Comprueba que aparezca la noticia correcta
    assert debe_salir in contenido
    assert no_debe_salir not in contenido


# Verifica que el filtro por lugar funcione correctamente
def test_filtro_por_lugar(client, noticia_cali, noticia_palmira):
    respuesta = client.get(reverse("inicio"), {"lugar": "Cali"})
    contenido = respuesta.content.decode()

    # Comprueba que solo aparezca la noticia de Cali
    assert noticia_cali.titulo in contenido
    assert noticia_palmira.titulo not in contenido


# Verifica la informacion del detalle y las noticias recientes
def test_detalle_noticia_muestra_info_y_recientes(client, noticia_cali, noticia_palmira):
    respuesta = client.get(reverse("detalle_noticia", args=[noticia_cali.id]))
    contenido = respuesta.content.decode()

    # Comprueba que cargue el detalle y muestre la informacion
    assert respuesta.status_code == 200
    assert noticia_cali.descripcion in contenido
    assert noticia_palmira.titulo in contenido  # Muestra noticias recientes


# Verifica que una noticia inexistente muestre error 404
def test_detalle_noticia_que_no_existe_da_404(client, db):
    respuesta = client.get(reverse("detalle_noticia", args=[9999]))
    assert respuesta.status_code == 404


# Verifica que la tabla de noticias cargue correctamente
def test_vista_archivo_tabla_noticias(client, noticia_cali, noticia_palmira):
    respuesta = client.get(reverse("tabla_noticias"))
    contenido = respuesta.content.decode()

    # Comprueba que cargue la tabla y muestre las noticias
    assert respuesta.status_code == 200
    assert noticia_cali.titulo in contenido
    assert noticia_palmira.titulo in contenido