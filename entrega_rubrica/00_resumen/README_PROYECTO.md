# Gestion de resultados de loteria

Proyecto Django para administrar resultados de loteria mediante operaciones CRUD completas: registrar, actualizar, borrar y listar numeros.

## Funcionalidades

- Registrar un resultado con sorteo, numero ganador, serie opcional, fecha y observaciones.
- Actualizar resultados existentes con las mismas validaciones del registro.
- Borrar resultados mediante pantalla de confirmacion.
- Listar resultados ordenados por fecha de sorteo descendente.
- Validar duplicados por sorteo, fecha, numero y serie.
- Normalizar numeros cortos con ceros a la izquierda.
- Ejecutar pruebas automatizadas de modelo, formulario, vistas y URLs.

## Estructura principal

```text
gestion_loteria_resultados/
|-- loteria_project/          Configuracion global de Django
|-- loteria/                  App principal del CRUD
|   |-- models.py             Modelo RegistroLoteria
|   |-- forms.py              Validaciones de formulario
|   |-- views.py              Vistas registrar, actualizar, borrar y listar
|   |-- urls.py               Rutas de la app
|   |-- templates/loteria/    Interfaz HTML
|   |-- static/loteria/       Estilos CSS
|   `-- tests/                Pruebas automatizadas
|-- docs/
|   |-- Casos_de_Uso_Loteria.md
|   |-- Casos_de_Uso_Loteria.docx
|   |-- casos_uso/            CU-001 a CU-004 en Markdown
|   `-- diagramas/            Diagramas PlantUML CU y DS
|-- scripts/
|   `-- build_casos_docx.py   Generador del DOCX de casos de uso
|-- manage.py
`-- requirements.txt
```

## Instalacion local

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Abrir en el navegador:

```text
http://127.0.0.1:8000/loteria/
```

## Pruebas

```bash
python manage.py test loteria --verbosity=2
```

Resultado de la verificacion local:

```text
Ran 37 tests
OK
```

## Casos de uso y diagramas

- `docs/casos_uso/CU-001-Registrar-numero-loteria.md`
- `docs/casos_uso/CU-002-Actualizar-numero-loteria.md`
- `docs/casos_uso/CU-003-Borrar-numero-loteria.md`
- `docs/casos_uso/CU-004-Listar-numeros-loteria.md`
- `docs/Casos_de_Uso_Loteria.md`
- `docs/Casos_de_Uso_Loteria.docx`
- `docs/diagramas/CU-Gestion-resultados-loteria.puml`
- `docs/diagramas/DS-001-Registrar-numero-loteria.puml`
- `docs/diagramas/DS-002-Actualizar-numero-loteria.puml`
- `docs/diagramas/DS-003-Borrar-numero-loteria.puml`
- `docs/diagramas/DS-004-Listar-numeros-loteria.puml`

## Trazabilidad resumida

| Caso | Ruta | Vista | Test clave |
|---|---|---|---|
| CU-001 Registrar | `/loteria/registrar/` | `registrar_numero` | `test_registrar_post_valido_crea_registro` |
| CU-002 Actualizar | `/loteria/<id>/actualizar/` | `actualizar_numero` | `test_actualizar_post_valido_modifica_registro` |
| CU-003 Borrar | `/loteria/<id>/borrar/` | `borrar_numero` | `test_borrar_post_elimina_registro` |
| CU-004 Listar | `/loteria/` | `listar_numeros` | `test_listar_muestra_numero_registrado` |

## Nota para PythonAnywhere

El proyecto usa SQLite y Django 5.2. Para desplegarlo en PythonAnywhere, subir el repositorio, instalar `requirements.txt`, ejecutar migraciones y configurar el WSGI apuntando a `loteria_project.wsgi`.
