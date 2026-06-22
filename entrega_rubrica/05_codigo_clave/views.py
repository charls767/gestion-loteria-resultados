from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import RegistroLoteriaForm
from .models import RegistroLoteria


def listar_numeros(request):
    registros = RegistroLoteria.objects.all()
    return render(
        request,
        "loteria/lista.html",
        {
            "registros": registros,
            "total_registros": registros.count(),
        },
    )


def registrar_numero(request):
    if request.method == "POST":
        form = RegistroLoteriaForm(request.POST)
        if form.is_valid():
            registro = form.save()
            messages.success(
                request,
                f"Resultado {registro.numero} registrado correctamente.",
            )
            return redirect("loteria:listar")
        messages.error(request, "Revisa los datos antes de guardar el resultado.")
    else:
        form = RegistroLoteriaForm()

    return render(
        request,
        "loteria/formulario.html",
        {
            "form": form,
            "titulo": "Registrar numero de loteria",
            "subtitulo": "Captura el resultado oficial publicado para un sorteo.",
            "texto_boton": "Guardar resultado",
        },
    )


def actualizar_numero(request, pk):
    registro = get_object_or_404(RegistroLoteria, pk=pk)
    if request.method == "POST":
        form = RegistroLoteriaForm(request.POST, instance=registro)
        if form.is_valid():
            registro = form.save()
            messages.success(
                request,
                f"Resultado {registro.numero} actualizado correctamente.",
            )
            return redirect("loteria:listar")
        messages.error(request, "Revisa los datos antes de actualizar el resultado.")
    else:
        form = RegistroLoteriaForm(instance=registro)

    return render(
        request,
        "loteria/formulario.html",
        {
            "form": form,
            "registro": registro,
            "titulo": "Actualizar numero de loteria",
            "subtitulo": "Modifica la informacion del resultado seleccionado.",
            "texto_boton": "Actualizar resultado",
        },
    )


def borrar_numero(request, pk):
    registro = get_object_or_404(RegistroLoteria, pk=pk)
    if request.method == "POST":
        numero = registro.numero
        registro.delete()
        messages.success(request, f"Resultado {numero} borrado correctamente.")
        return redirect("loteria:listar")

    return render(
        request,
        "loteria/confirmar_borrar.html",
        {"registro": registro},
    )
