from datetime import date
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "Casos_de_Uso_Loteria.docx"


CASES = [
    {
        "id": "CU-001",
        "name": "Registrar numero de loteria",
        "purpose": "Permitir que el administrador registre un resultado oficial con sorteo, numero ganador, serie opcional, fecha y observaciones.",
        "trigger": "El administrador selecciona Registrar desde el modulo de resultados.",
        "pre": "La aplicacion esta disponible y el administrador conoce el resultado oficial.",
        "post_ok": "El resultado queda persistido y aparece en el listado principal.",
        "post_fail": "No se crea ningun registro y el formulario muestra errores.",
        "flow": [
            "El administrador ingresa al modulo de resultados de loteria.",
            "El sistema muestra el formulario de registro.",
            "El administrador diligencia sorteo, numero, serie opcional, fecha y observaciones.",
            "El administrador selecciona Guardar resultado.",
            "El sistema valida campos obligatorios, formato y duplicidad.",
            "El sistema normaliza numero y serie cuando aplica.",
            "El sistema guarda el resultado.",
            "El sistema redirige al listado con mensaje de confirmacion.",
        ],
        "alternates": [
            ("FA-1", "Campos obligatorios incompletos: se muestran errores y no se guarda."),
            ("FA-2", "Numero o serie invalidos: se informa el campo que incumple la regla."),
            ("FA-3", "Resultado duplicado: se cancela la operacion y se conserva el formulario."),
        ],
        "rules": [
            "El numero ganador se almacena con cuatro digitos.",
            "La serie es opcional y se almacena con tres digitos cuando se informa.",
            "No se permiten duplicados por sorteo, fecha, numero y serie.",
        ],
        "trace": ["registrar_numero", "RegistroLoteriaForm", "formulario.html", "DS-001-Registrar-numero-loteria.puml"],
    },
    {
        "id": "CU-002",
        "name": "Actualizar numero de loteria",
        "purpose": "Permitir la correccion controlada de un resultado previamente registrado.",
        "trigger": "El administrador selecciona Editar sobre un resultado del listado.",
        "pre": "Existe al menos un resultado registrado.",
        "post_ok": "El resultado queda actualizado sin cambiar su identidad.",
        "post_fail": "El resultado original permanece sin cambios.",
        "flow": [
            "El administrador consulta el listado de resultados.",
            "El sistema muestra resultados con acciones por fila.",
            "El administrador selecciona Editar.",
            "El sistema recupera el registro por identificador.",
            "El sistema muestra el formulario precargado.",
            "El administrador modifica los campos requeridos.",
            "El sistema valida el formulario excluyendo el registro actual de la busqueda de duplicados.",
            "El sistema guarda los cambios y redirige al listado.",
        ],
        "alternates": [
            ("FA-1", "Registro inexistente: el sistema responde 404."),
            ("FA-2", "Datos invalidos: se muestran errores y no se actualiza."),
            ("FA-3", "Actualizacion duplicada: se rechaza el cambio y se conserva el registro original."),
        ],
        "rules": [
            "La actualizacion usa las mismas reglas de validacion del registro.",
            "La busqueda de duplicados excluye la instancia editada.",
            "La fecha de actualizacion se modifica automaticamente.",
        ],
        "trace": ["actualizar_numero", "RegistroLoteriaForm", "formulario.html", "DS-002-Actualizar-numero-loteria.puml"],
    },
    {
        "id": "CU-003",
        "name": "Borrar numero de loteria",
        "purpose": "Eliminar un resultado creado por error o que no debe permanecer en el historial.",
        "trigger": "El administrador selecciona Borrar sobre un resultado del listado.",
        "pre": "Existe al menos un resultado registrado.",
        "post_ok": "El resultado se elimina y deja de aparecer en el listado.",
        "post_fail": "El resultado permanece sin cambios.",
        "flow": [
            "El administrador consulta el listado.",
            "El administrador selecciona Borrar.",
            "El sistema recupera el registro por identificador.",
            "El sistema muestra una pantalla de confirmacion.",
            "El administrador selecciona Confirmar borrado.",
            "El sistema elimina el registro.",
            "El sistema redirige al listado con mensaje de confirmacion.",
        ],
        "alternates": [
            ("FA-1", "Registro inexistente: el sistema responde 404."),
            ("FA-2", "Cancelacion: el administrador vuelve al listado sin alterar datos."),
        ],
        "rules": [
            "La eliminacion solo se ejecuta por POST confirmado.",
            "La vista GET de borrado no altera la base de datos.",
            "El sistema informa el resultado de la operacion.",
        ],
        "trace": ["borrar_numero", "No aplica", "confirmar_borrar.html", "DS-003-Borrar-numero-loteria.puml"],
    },
    {
        "id": "CU-004",
        "name": "Listar numeros de loteria",
        "purpose": "Presentar el historial de resultados registrados para consulta y administracion.",
        "trigger": "El administrador ingresa al modulo o vuelve desde otra operacion CRUD.",
        "pre": "La aplicacion se encuentra disponible.",
        "post_ok": "El sistema muestra total, tabla de resultados y acciones.",
        "post_fail": "Si no hay datos, se muestra estado vacio y enlace de registro.",
        "flow": [
            "El administrador accede a la ruta principal del modulo.",
            "El sistema consulta los resultados registrados.",
            "El sistema ordena por fecha de sorteo descendente.",
            "El sistema calcula el total de registros.",
            "El sistema muestra sorteo, numero, serie, fecha, actualizacion y acciones.",
            "El administrador puede registrar, editar o borrar.",
        ],
        "alternates": [
            ("FA-1", "Sin resultados: el sistema muestra estado vacio con acceso a registrar el primer numero."),
        ],
        "rules": [
            "El listado muestra primero los resultados mas recientes.",
            "Cada fila expone acciones de actualizacion y borrado.",
            "La vista informa el total de registros existentes.",
        ],
        "trace": ["listar_numeros", "No aplica", "lista.html", "DS-004-Listar-numeros-loteria.puml"],
    },
]


def set_run_font(run, name="Calibri", size=11, color=None, bold=None):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:ascii"), name)
    run._element.rPr.rFonts.set(qn("w:hAnsi"), name)
    run.font.size = Pt(size)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    if bold is not None:
        run.bold = bold


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for side, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{side}"))
        if node is None:
            node = OxmlElement(f"w:{side}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths):
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    tbl_pr = table._tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), "9360")
    tbl_w.set(qn("w:type"), "dxa")

    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), "120")
    tbl_ind.set(qn("w:type"), "dxa")

    layout = tbl_pr.find(qn("w:tblLayout"))
    if layout is None:
        layout = OxmlElement("w:tblLayout")
        tbl_pr.append(layout)
    layout.set(qn("w:type"), "fixed")

    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            cell.width = widths[idx]
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_margins(cell)


def add_table(doc, headers, rows, widths_inches):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    widths = [Inches(w) for w in widths_inches]
    set_table_geometry(table, widths)

    for idx, header in enumerate(headers):
        cell = table.rows[0].cells[idx]
        set_cell_shading(cell, "E8EEF5")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(header)
        set_run_font(run, size=10, color="0B2545", bold=True)

    for row in rows:
        cells = table.add_row().cells
        for idx, value in enumerate(row):
            cell = cells[idx]
            p = cell.paragraphs[0]
            run = p.add_run(str(value))
            set_run_font(run, size=10, color="172033")
    doc.add_paragraph()
    return table


def add_heading(doc, text, level):
    paragraph = doc.add_heading(text, level=level)
    for run in paragraph.runs:
        set_run_font(run, size={1: 16, 2: 13, 3: 12}.get(level, 11), color="2E74B5" if level < 3 else "1F4D78", bold=True)
    return paragraph


def add_numbered_list(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        run = p.add_run(item)
        set_run_font(run, size=10.5)


def add_bullet_list(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.25
        run = p.add_run(item)
        set_run_font(run, size=10.5)


def configure_document(doc):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
    normal._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.25

    for name, size, before, after, color in (
        ("Heading 1", 16, 18, 10, "2E74B5"),
        ("Heading 2", 13, 14, 7, "2E74B5"),
        ("Heading 3", 12, 10, 5, "1F4D78"),
    ):
        style = styles[name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style._element.rPr.rFonts.set(qn("w:ascii"), "Calibri")
        style._element.rPr.rFonts.set(qn("w:hAnsi"), "Calibri")
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.line_spacing = 1.25


def build():
    doc = Document()
    configure_document(doc)

    title = doc.add_paragraph()
    title.paragraph_format.space_after = Pt(6)
    run = title.add_run("Casos de Uso - Gestion de Resultados de Loteria")
    set_run_font(run, size=20, color="0B2545", bold=True)

    subtitle = doc.add_paragraph()
    run = subtitle.add_run("Proyecto Django CRUD con trazabilidad a diagramas de secuencia y pruebas automatizadas.")
    set_run_font(run, size=11, color="5D6677")

    add_table(
        doc,
        ["Campo", "Detalle"],
        [
            ["Proyecto", "gestion_loteria_resultados"],
            ["Framework", "Django 5.2"],
            ["Fecha del documento", date.today().strftime("%Y-%m-%d")],
            ["Operaciones cubiertas", "Registrar, actualizar, borrar y listar numeros de loteria"],
            ["Preset visual", "compact_reference_guide"],
        ],
        [1.875, 4.625],
    )

    add_heading(doc, "1. Alcance funcional", 1)
    p = doc.add_paragraph()
    p.add_run(
        "El sistema administra resultados de loteria mediante un CRUD completo. "
        "Cada resultado contiene nombre del sorteo, numero ganador, serie opcional, "
        "fecha del sorteo, observaciones y marcas automaticas de auditoria basica."
    )

    add_heading(doc, "2. Reglas generales", 1)
    add_bullet_list(
        doc,
        [
            "El numero ganador se almacena con cuatro digitos para preservar ceros a la izquierda.",
            "La serie es opcional y se normaliza a tres digitos cuando se informa.",
            "No se permiten duplicados por sorteo, fecha, numero y serie.",
            "Actualizar y borrar requieren que el registro exista; si no existe, se responde 404.",
            "El borrado se ejecuta unicamente por POST confirmado.",
        ],
    )

    add_heading(doc, "3. Indice de casos de uso", 1)
    add_table(
        doc,
        ["ID", "Caso de uso", "Objetivo"],
        [[case["id"], case["name"], case["purpose"]] for case in CASES],
        [0.75, 1.75, 4.0],
    )

    for case in CASES:
        add_heading(doc, f"{case['id']} - {case['name']}", 1)
        add_table(
            doc,
            ["Elemento", "Descripcion"],
            [
                ["Actor principal", "Administrador del sistema"],
                ["Proposito", case["purpose"]],
                ["Disparador", case["trigger"]],
                ["Precondicion", case["pre"]],
                ["Postcondicion de exito", case["post_ok"]],
                ["Postcondicion de falla", case["post_fail"]],
            ],
            [1.875, 4.625],
        )

        add_heading(doc, "Flujo basico", 2)
        add_numbered_list(doc, case["flow"])

        add_heading(doc, "Flujos alternativos", 2)
        add_table(
            doc,
            ["ID", "Descripcion"],
            case["alternates"],
            [0.75, 5.75],
        )

        add_heading(doc, "Reglas de negocio", 2)
        add_bullet_list(doc, case["rules"])

        add_heading(doc, "Trazabilidad tecnica", 2)
        add_table(
            doc,
            ["Vista", "Formulario", "Template", "Diagrama"],
            [case["trace"]],
            [1.5, 1.65, 1.65, 1.7],
        )

    add_heading(doc, "4. Evidencia de pruebas", 1)
    p = doc.add_paragraph()
    p.add_run(
        "La suite automatizada contiene 37 pruebas de modelo, formulario, vistas y URLs. "
        "La ejecucion local con el comando python manage.py test loteria --verbosity=2 finalizo en estado OK."
    )

    footer = doc.sections[0].footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = footer.add_run("Gestion de Loteria - Casos de uso")
    set_run_font(run, size=9, color="5D6677")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    build()
