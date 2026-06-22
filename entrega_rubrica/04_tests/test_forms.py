from datetime import date

from django.test import TestCase

from loteria.forms import RegistroLoteriaForm
from loteria.models import RegistroLoteria


class RegistroLoteriaFormTest(TestCase):
    def datos_validos(self, **reemplazos):
        datos = {
            "nombre_sorteo": "Loteria Nacional",
            "numero": "4521",
            "serie": "083",
            "fecha_sorteo": "2026-06-20",
            "observaciones": "Resultado confirmado.",
        }
        datos.update(reemplazos)
        return datos

    def test_formulario_valido(self):
        form = RegistroLoteriaForm(data=self.datos_validos())
        self.assertTrue(form.is_valid())

    def test_numero_corto_se_normaliza_con_ceros(self):
        form = RegistroLoteriaForm(data=self.datos_validos(numero="7"))
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["numero"], "0007")

    def test_serie_corta_se_normaliza_con_ceros(self):
        form = RegistroLoteriaForm(data=self.datos_validos(serie="5"))
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["serie"], "005")

    def test_serie_vacia_es_valida(self):
        form = RegistroLoteriaForm(data=self.datos_validos(serie=""))
        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["serie"], "")

    def test_numero_con_letras_es_invalido(self):
        form = RegistroLoteriaForm(data=self.datos_validos(numero="45A1"))
        self.assertFalse(form.is_valid())
        self.assertIn("numero", form.errors)

    def test_nombre_sorteo_muy_corto_es_invalido(self):
        form = RegistroLoteriaForm(data=self.datos_validos(nombre_sorteo="AB"))
        self.assertFalse(form.is_valid())
        self.assertIn("nombre_sorteo", form.errors)

    def test_no_permite_resultado_duplicado(self):
        RegistroLoteria.objects.create(
            nombre_sorteo="Loteria Nacional",
            numero="4521",
            serie="083",
            fecha_sorteo=date(2026, 6, 20),
        )
        form = RegistroLoteriaForm(data=self.datos_validos())
        self.assertFalse(form.is_valid())
        self.assertIn("__all__", form.errors)

    def test_actualizar_mismo_registro_no_cuenta_como_duplicado(self):
        registro = RegistroLoteria.objects.create(
            nombre_sorteo="Loteria Nacional",
            numero="4521",
            serie="083",
            fecha_sorteo=date(2026, 6, 20),
        )
        form = RegistroLoteriaForm(data=self.datos_validos(), instance=registro)
        self.assertTrue(form.is_valid())
