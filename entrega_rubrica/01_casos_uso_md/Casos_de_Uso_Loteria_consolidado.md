# Casos de uso - Gestion de resultados de loteria

## Alcance

Este documento consolida los casos de uso implementados en el proyecto Django `gestion_loteria_resultados`. El sistema permite administrar resultados de loteria mediante operaciones CRUD completas: registrar, actualizar, borrar y listar numeros.

## Actores

- **Administrador del sistema:** Usuario responsable de consultar resultados oficiales, registrarlos, corregirlos y eliminar registros creados por error.
- **Sistema Django:** Aplicacion que valida datos, aplica reglas de negocio, persiste informacion y presenta respuestas al usuario.

## Reglas generales

- El numero ganador se guarda con cuatro digitos para preservar ceros a la izquierda.
- La serie es opcional y se guarda con tres digitos cuando se informa.
- No se permiten registros duplicados por sorteo, fecha, numero y serie.
- Las operaciones de actualizacion y borrado requieren que el registro exista; de lo contrario se responde con 404.
- La eliminacion solo se ejecuta con POST confirmado.

## Indice de casos de uso

| ID | Caso de uso | Objetivo | Archivo |
|---|---|---|---|
| CU-001 | Registrar numero de loteria | Crear un resultado oficial en la base de datos. | `casos_uso/CU-001-Registrar-numero-loteria.md` |
| CU-002 | Actualizar numero de loteria | Corregir un resultado existente. | `casos_uso/CU-002-Actualizar-numero-loteria.md` |
| CU-003 | Borrar numero de loteria | Eliminar un resultado confirmado por el administrador. | `casos_uso/CU-003-Borrar-numero-loteria.md` |
| CU-004 | Listar numeros de loteria | Consultar el historial de resultados registrados. | `casos_uso/CU-004-Listar-numeros-loteria.md` |

## Trazabilidad general

| Caso | Vista Django | Template | Test principal | Diagrama |
|---|---|---|---|---|
| CU-001 | `registrar_numero` | `formulario.html` | `test_registrar_post_valido_crea_registro` | `diagramas/DS-001-Registrar-numero-loteria.puml` |
| CU-002 | `actualizar_numero` | `formulario.html` | `test_actualizar_post_valido_modifica_registro` | `diagramas/DS-002-Actualizar-numero-loteria.puml` |
| CU-003 | `borrar_numero` | `confirmar_borrar.html` | `test_borrar_post_elimina_registro` | `diagramas/DS-003-Borrar-numero-loteria.puml` |
| CU-004 | `listar_numeros` | `lista.html` | `test_listar_muestra_numero_registrado` | `diagramas/DS-004-Listar-numeros-loteria.puml` |

## Resumen de pruebas ejecutadas

La suite automatizada contiene pruebas de modelo, formulario, vistas y URLs. En la verificacion local se ejecutaron 37 tests con `python manage.py test loteria --verbosity=2`, todos finalizados en estado OK.
