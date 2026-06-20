from datetime import date

from django.core.exceptions import ValidationError
from django.test import TestCase

from loteria.models import RegistroLoteria


class RegistroLoteriaModelTest(TestCase):
    def setUp(self):
        self.registro = RegistroLoteria.objects.create(
            nombre_sorteo="Loteria Nacional",
            numero="4521",
            serie="083",
            fecha_sorteo=date(2026, 6, 20),
            observaciones="Resultado oficial publicado.",
        )

    def test_crear_registro_loteria(self):
        self.assertEqual(RegistroLoteria.objects.count(), 1)
        self.assertEqual(self.registro.numero, "4521")
        self.assertEqual(self.registro.serie, "083")

    def test_str_incluye_sorteo_numero_serie_y_fecha(self):
        esperado = "Loteria Nacional - 4521 serie 083 (2026-06-20)"
        self.assertEqual(str(self.registro), esperado)

    def test_numero_debe_tener_cuatro_digitos(self):
        registro = RegistroLoteria(
            nombre_sorteo="Loteria Nacional",
            numero="123",
            fecha_sorteo=date(2026, 6, 20),
        )
        with self.assertRaises(ValidationError):
            registro.full_clean()

    def test_numero_rechaza_letras(self):
        registro = RegistroLoteria(
            nombre_sorteo="Loteria Nacional",
            numero="12A4",
            fecha_sorteo=date(2026, 6, 20),
        )
        with self.assertRaises(ValidationError):
            registro.full_clean()

    def test_serie_es_opcional(self):
        registro = RegistroLoteria(
            nombre_sorteo="Loteria Nacional",
            numero="0007",
            serie="",
            fecha_sorteo=date(2026, 6, 21),
        )
        registro.full_clean()
        registro.save()
        self.assertEqual(RegistroLoteria.objects.count(), 2)

    def test_ordenamiento_muestra_fecha_mas_reciente_primero(self):
        RegistroLoteria.objects.create(
            nombre_sorteo="Loteria Nacional",
            numero="1111",
            fecha_sorteo=date(2026, 6, 21),
        )
        primero = RegistroLoteria.objects.first()
        self.assertEqual(primero.numero, "1111")
