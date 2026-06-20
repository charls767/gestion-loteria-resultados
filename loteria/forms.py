from django import forms

from .models import RegistroLoteria


class RegistroLoteriaForm(forms.ModelForm):
    class Meta:
        model = RegistroLoteria
        fields = [
            "nombre_sorteo",
            "numero",
            "serie",
            "fecha_sorteo",
            "observaciones",
        ]
        labels = {
            "nombre_sorteo": "Nombre del sorteo",
            "numero": "Numero ganador",
            "serie": "Serie",
            "fecha_sorteo": "Fecha del sorteo",
            "observaciones": "Observaciones",
        }
        widgets = {
            "nombre_sorteo": forms.TextInput(
                attrs={
                    "class": "control",
                    "placeholder": "Ej: Loteria Nacional",
                    "maxlength": "80",
                }
            ),
            "numero": forms.TextInput(
                attrs={
                    "class": "control",
                    "placeholder": "Ej: 4521 o 007",
                    "inputmode": "numeric",
                    "maxlength": "4",
                }
            ),
            "serie": forms.TextInput(
                attrs={
                    "class": "control",
                    "placeholder": "Ej: 083",
                    "inputmode": "numeric",
                    "maxlength": "3",
                }
            ),
            "fecha_sorteo": forms.DateInput(
                attrs={"class": "control", "type": "date"}
            ),
            "observaciones": forms.Textarea(
                attrs={
                    "class": "control",
                    "rows": "4",
                    "placeholder": "Fuente consultada, aclaraciones o notas internas.",
                }
            ),
        }

    def clean_nombre_sorteo(self):
        nombre = self.cleaned_data.get("nombre_sorteo", "").strip()
        if len(nombre) < 3:
            raise forms.ValidationError("El nombre del sorteo debe tener al menos 3 caracteres.")
        return nombre

    def clean_numero(self):
        numero = self.cleaned_data.get("numero", "").strip()
        if not numero.isdigit():
            raise forms.ValidationError("El numero solo puede contener digitos.")
        if len(numero) > 4:
            raise forms.ValidationError("El numero no puede superar 4 digitos.")
        return numero.zfill(4)

    def clean_serie(self):
        serie = self.cleaned_data.get("serie", "").strip()
        if not serie:
            return ""
        if not serie.isdigit():
            raise forms.ValidationError("La serie solo puede contener digitos.")
        if len(serie) > 3:
            raise forms.ValidationError("La serie no puede superar 3 digitos.")
        return serie.zfill(3)

    def clean(self):
        cleaned_data = super().clean()
        nombre = cleaned_data.get("nombre_sorteo")
        fecha = cleaned_data.get("fecha_sorteo")
        numero = cleaned_data.get("numero")
        serie = cleaned_data.get("serie", "")

        if nombre and fecha and numero is not None:
            duplicados = RegistroLoteria.objects.filter(
                nombre_sorteo=nombre,
                fecha_sorteo=fecha,
                numero=numero,
                serie=serie,
            )
            if self.instance.pk:
                duplicados = duplicados.exclude(pk=self.instance.pk)
            if duplicados.exists():
                raise forms.ValidationError(
                    "Ya existe un resultado con el mismo sorteo, fecha, numero y serie."
                )
        return cleaned_data
