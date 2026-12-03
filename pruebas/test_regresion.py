from django.urls import reverse


def test_busqueda_con_espacios_al_inicio_y_final_funciona(client, noticia_cali):
    # Si alguien escribe con espacios de mas, el .strip() de la vista debe limpiarlo
    respuesta = client.get(reverse("inicio"), {"q": "   Cali   "})
    assert respuesta.status_code == 200
    assert noticia_cali.titulo in respuesta.content.decode()