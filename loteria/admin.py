from django.contrib import admin
from .models import RegistroLoteria


@admin.register(RegistroLoteria)
class RegistroLoteriaAdmin(admin.ModelAdmin):
    list_display = [
        "nombre_sorteo",
        "numero",
        "serie",
        "fecha_sorteo",
        "creado_en",
    ]
    list_filter = ["nombre_sorteo", "fecha_sorteo"]
    search_fields = ["nombre_sorteo", "numero", "serie"]
    ordering = ["-fecha_sorteo", "nombre_sorteo", "numero"]
