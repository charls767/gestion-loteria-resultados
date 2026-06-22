from datetime import date

from django.test import TestCase
from django.urls import reverse

from loteria.models import RegistroLoteria


class RegistroLoteriaViewTest(TestCase):
    def setUp(self):
        self.registro = RegistroLoteria.objects.create(
            nombre_sorteo="Loteria Nacional",
            numero="4521",
            serie="083",
            fecha_sorteo=date(2026, 6, 20),
            observaciones="Resultado de prueba.",
        )

    def datos_validos(self, **reemplazos):
        datos = {
            "nombre_sorteo": "Astro Sol",
            "numero": "9012",
            "serie": "",
            "fecha_sorteo": "2026-06-21",
            "observaciones": "Nuevo resultado.",
        }
        datos.update(reemplazos)
        return datos

    def test_listar_status_200(self):
        respuesta = self.client.get(reverse("loteria:listar"))
        self.assertEqual(respuesta.status_code, 200)

    def test_listar_usa_template_correcto(self):
        respuesta = self.client.get(reverse("loteria:listar"))
        self.assertTemplateUsed(respuesta, "loteria/lista.html")

    def test_listar_muestra_numero_registrado(self):
        respuesta = self.client.get(reverse("loteria:listar"))
        self.assertContains(respuesta, "4521")
        self.assertContains(respuesta, "Loteria Nacional")

    def test_registrar_get_muestra_formulario(self):
        respuesta = self.client.get(reverse("loteria:registrar"))
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("form", respuesta.context)

    def test_registrar_post_valido_crea_registro(self):
        self.client.post(reverse("loteria:registrar"), self.datos_validos())
        self.assertTrue(RegistroLoteria.objects.filter(numero="9012").exists())
        self.assertEqual(RegistroLoteria.objects.count(), 2)

    def test_registrar_post_valido_redirige_a_listar(self):
        respuesta = self.client.post(reverse("loteria:registrar"), self.datos_validos())
        self.assertRedirects(respuesta, reverse("loteria:listar"))

    def test_registrar_post_invalido_no_persiste(self):
        self.client.post(
            reverse("loteria:registrar"),
            self.datos_validos(numero="ABCD"),
        )
        self.assertEqual(RegistroLoteria.objects.count(), 1)

    def test_actualizar_get_muestra_formulario_con_datos(self):
        respuesta = self.client.get(
            reverse("loteria:actualizar", args=[self.registro.pk])
        )
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "4521")

    def test_actualizar_post_valido_modifica_registro(self):
        self.client.post(
            reverse("loteria:actualizar", args=[self.registro.pk]),
            {
                "nombre_sorteo": "Loteria Nacional",
                "numero": "7777",
                "serie": "083",
                "fecha_sorteo": "2026-06-20",
                "observaciones": "Resultado corregido.",
            },
        )
        self.registro.refresh_from_db()
        self.assertEqual(self.registro.numero, "7777")
        self.assertEqual(self.registro.observaciones, "Resultado corregido.")

    def test_actualizar_post_valido_redirige_a_listar(self):
        respuesta = self.client.post(
            reverse("loteria:actualizar", args=[self.registro.pk]),
            {
                "nombre_sorteo": "Loteria Nacional",
                "numero": "7777",
                "serie": "083",
                "fecha_sorteo": "2026-06-20",
                "observaciones": "Resultado corregido.",
            },
        )
        self.assertRedirects(respuesta, reverse("loteria:listar"))

    def test_actualizar_inexistente_retorna_404(self):
        respuesta = self.client.get(reverse("loteria:actualizar", args=[9999]))
        self.assertEqual(respuesta.status_code, 404)

    def test_borrar_get_muestra_confirmacion_sin_eliminar(self):
        respuesta = self.client.get(reverse("loteria:borrar", args=[self.registro.pk]))
        self.assertEqual(respuesta.status_code, 200)
        self.assertContains(respuesta, "Confirmar borrado")
        self.assertEqual(RegistroLoteria.objects.count(), 1)

    def test_borrar_post_elimina_registro(self):
        self.client.post(reverse("loteria:borrar", args=[self.registro.pk]))
        self.assertEqual(RegistroLoteria.objects.count(), 0)

    def test_borrar_post_redirige_a_listar(self):
        respuesta = self.client.post(reverse("loteria:borrar", args=[self.registro.pk]))
        self.assertRedirects(respuesta, reverse("loteria:listar"))

    def test_borrar_inexistente_retorna_404(self):
        respuesta = self.client.get(reverse("loteria:borrar", args=[9999]))
        self.assertEqual(respuesta.status_code, 404)
