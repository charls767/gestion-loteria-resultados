from django.db import models
from django.core.validators import RegexValidator


class RegistroLoteria(models.Model):
    nombre_sorteo = models.CharField(
        max_length=80,
        verbose_name="Nombre del sorteo",
        help_text="Ejemplo: Loteria Nacional, Astro Sol, Baloto",
    )
    numero = models.CharField(
        max_length=4,
        verbose_name="Numero ganador",
        validators=[
            RegexValidator(
                regex=r"^\d{4}$",
                message="El numero debe tener exactamente 4 digitos.",
            )
        ],
        help_text="Se guardan ceros a la izquierda, por ejemplo 0007.",
    )
    serie = models.CharField(
        max_length=3,
        blank=True,
        verbose_name="Serie",
        validators=[
            RegexValidator(
                regex=r"^\d{1,3}$",
                message="La serie debe contener entre 1 y 3 digitos.",
            )
        ],
        help_text="Campo opcional cuando el sorteo publica serie.",
    )
    fecha_sorteo = models.DateField(verbose_name="Fecha del sorteo")
    observaciones = models.TextField(
        blank=True,
        verbose_name="Observaciones",
        help_text="Notas internas sobre el resultado o la fuente consultada.",
    )
    creado_en = models.DateTimeField(auto_now_add=True, verbose_name="Creado en")
    actualizado_en = models.DateTimeField(auto_now=True, verbose_name="Actualizado en")

    class Meta:
        ordering = ["-fecha_sorteo", "nombre_sorteo", "numero"]
        verbose_name = "Registro de loteria"
        verbose_name_plural = "Registros de loteria"
        constraints = [
            models.UniqueConstraint(
                fields=["nombre_sorteo", "fecha_sorteo", "numero", "serie"],
                name="registro_loteria_unico_por_sorteo_fecha_numero_serie",
            )
        ]

    def __str__(self):
        serie = f" serie {self.serie}" if self.serie else ""
        return f"{self.nombre_sorteo} - {self.numero}{serie} ({self.fecha_sorteo:%Y-%m-%d})"
