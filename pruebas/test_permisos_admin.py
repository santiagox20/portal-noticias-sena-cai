# Importa pytest para realizar las pruebas
import pytest


# Prueba que un usuario anonimo no pueda entrar al administrador
@pytest.mark.parametrize(
    "ruta",
    [
        "/admin/",
        "/admin/noticias/noticia/",
        "/admin/noticias/noticia/add/",
    ],
    ids=["panel principal", "listado noticias", "crear noticia"],
)
def test_anonimo_no_entra_al_admin(client, db, ruta):

    # Intenta ingresar a la ruta indicada
    respuesta = client.get(ruta)

    # Comprueba que redirija al inicio de sesion
    assert respuesta.status_code == 302
    assert "/admin/login/" in respuesta.url


# Verifica que un usuario normal no pueda entrar al administrador
def test_usuario_sin_staff_no_entra_al_admin(cliente_logueado):
    respuesta = cliente_logueado.get("/admin/noticias/noticia/")

    # Comprueba que sea redirigido
    assert respuesta.status_code == 302


# Verifica que un superusuario pueda gestionar las noticias
def test_superusuario_si_entra_a_gestionar_noticias(admin_client):
    respuesta = admin_client.get("/admin/noticias/noticia/")

    # Comprueba que pueda ingresar correctamente
    assert respuesta.status_code == 200