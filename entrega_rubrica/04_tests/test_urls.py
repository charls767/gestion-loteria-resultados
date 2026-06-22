from django.test import SimpleTestCase
from django.urls import resolve, reverse

from loteria import views


class RegistroLoteriaURLTest(SimpleTestCase):
    def test_url_listar_es_correcta(self):
        self.assertEqual(reverse("loteria:listar"), "/loteria/")

    def test_url_listar_resuelve_vista_correcta(self):
        self.assertEqual(resolve("/loteria/").func, views.listar_numeros)

    def test_url_registrar_es_correcta(self):
        self.assertEqual(reverse("loteria:registrar"), "/loteria/registrar/")

    def test_url_registrar_resuelve_vista_correcta(self):
        self.assertEqual(resolve("/loteria/registrar/").func, views.registrar_numero)

    def test_url_actualizar_es_correcta(self):
        self.assertEqual(reverse("loteria:actualizar", args=[1]), "/loteria/1/actualizar/")

    def test_url_actualizar_resuelve_vista_correcta(self):
        self.assertEqual(resolve("/loteria/1/actualizar/").func, views.actualizar_numero)

    def test_url_borrar_es_correcta(self):
        self.assertEqual(reverse("loteria:borrar", args=[1]), "/loteria/1/borrar/")

    def test_url_borrar_resuelve_vista_correcta(self):
        self.assertEqual(resolve("/loteria/1/borrar/").func, views.borrar_numero)
