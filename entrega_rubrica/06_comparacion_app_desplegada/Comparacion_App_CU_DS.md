# Comparacion exhaustiva entre aplicacion desplegada, CU y DS

Aplicacion revisada: https://caacevedo767.pythonanywhere.com/loteria/  
Fecha de revision: 2026-06-22  
Resultado general: La aplicacion desplegada coincide con los casos de uso y diagramas de secuencia diseñados para las operaciones CRUD solicitadas.

## 1. Evidencia tecnica de la revision

| Verificacion | Resultado observado |
|---|---|
| URL principal `/loteria/` | Responde HTTP 200. |
| Pantalla de listado | Muestra titulo "Numeros de loteria registrados", total de registros y estado vacio cuando no hay datos. |
| URL de registro `/loteria/registrar/` | Responde HTTP 200 y muestra formulario con nombre del sorteo, numero, serie, fecha y observaciones. |
| CSS estatico `/static/loteria/styles.css` | Responde HTTP 200 y contiene variables de estilo del proyecto. |
| Prueba de crear | Se creo un registro temporal con sorteo "Prueba Rubrica Codex". |
| Normalizacion | El numero enviado como `7` se visualizo como `0007`, segun RN-001. |
| Prueba de actualizar | El registro temporal fue actualizado a numero `1234`. |
| Prueba de borrar | El registro temporal fue eliminado correctamente. |
| Estado final | El listado quedo sin el registro temporal de prueba. |

## 2. Comparacion por caso de uso

| Caso | Diseño CU/DS | Evidencia en app desplegada | Veredicto |
|---|---|---|---|
| CU-001 Registrar numero de loteria | El CU exige formulario, validacion de datos, normalizacion, verificacion de duplicados, persistencia y redireccion al listado. El DS-001 modela GET del formulario, POST, validacion con `RegistroLoteriaForm`, consulta de duplicidad y guardado. | La ruta `/loteria/registrar/` mostro el formulario esperado. Se envio registro temporal con numero `7`; la app lo guardo y mostro como `0007`. La respuesta final volvio al listado. | Cumple. |
| CU-002 Actualizar numero de loteria | El CU exige cargar datos actuales, validar cambios, excluir el registro actual de duplicidad, guardar y redirigir. El DS-002 modela busqueda por id, formulario precargado y UPDATE. | Tras crear el registro temporal, aparecio accion de editar. Se actualizo el numero a `1234`; el listado mostro el valor corregido. | Cumple. |
| CU-003 Borrar numero de loteria | El CU exige confirmacion por GET, eliminacion solo por POST, redireccion y mensaje. El DS-003 modela busqueda por id, pantalla de confirmacion y DELETE. | La ruta de borrado respondio HTTP 200. El POST de confirmacion elimino el registro temporal y el listado dejo de mostrarlo. | Cumple. |
| CU-004 Listar numeros de loteria | El CU exige consultar registros, calcular total, ordenar por fecha descendente, mostrar acciones y estado vacio. El DS-004 modela consulta `objects.all()`, conteo y render condicional. | La ruta `/loteria/` mostro el total de registros, regla clave, acciones cuando habia registro temporal y estado vacio luego de eliminarlo. | Cumple. |

## 3. Comparacion contra reglas de negocio

| Regla | Evidencia | Estado |
|---|---|---|
| RN-001: numero con cuatro digitos | `7` se normalizo y visualizo como `0007`. | Cumple |
| RN-002: serie opcional y numerica | El formulario muestra serie como opcional y acepta serie numerica temporal. | Cumple |
| RN-003: no duplicados por sorteo, fecha, numero y serie | La regla esta implementada en `RegistroLoteriaForm` y cubierta por tests. No se forzo duplicado en produccion para no dejar datos innecesarios. | Cumple por codigo y tests |
| RN-004/RN-007: fechas automaticas | El modelo define `creado_en` y `actualizado_en`; el listado muestra fecha de actualizacion. | Cumple |
| RN-008: borrado por POST confirmado | La prueba uso GET para confirmacion y POST para eliminacion. | Cumple |

## 4. Comparacion contra pruebas automatizadas

| Area probada | Archivo | Relacion con CU/DS |
|---|---|---|
| Modelo | `04_tests/test_models.py` | Valida estructura, formato de numero, serie opcional, ordenamiento y representacion textual. |
| Formulario | `04_tests/test_forms.py` | Valida normalizacion, duplicados, datos invalidos y edicion sin falso duplicado. |
| Vistas | `04_tests/test_views.py` | Cubre registrar, actualizar, borrar y listar desde el cliente HTTP de Django. |
| URLs | `04_tests/test_urls.py` | Verifica que las rutas de los CU resuelvan a las vistas correctas. |

Resultado de pruebas locales: 37 tests ejecutados y finalizados en OK. La evidencia completa esta en `04_tests/evidencia_tests.txt`.

## 5. Hallazgos

- No se encontraron brechas funcionales entre la aplicacion desplegada y los CU/DS diseñados.
- La app desplegada expone correctamente la ruta principal, el formulario de registro, los enlaces de edicion y borrado, y el archivo CSS.
- El registro temporal usado para la revision fue eliminado al finalizar, por lo que no quedaron datos de prueba visibles.
- El enlace de PythonAnywhere cumple el requisito de publicacion de la rubrica.

## 6. Conclusiones

La aplicacion desplegada implementa de forma consistente los cuatro casos de uso solicitados por la rubrica. Los diagramas de secuencia corresponden con el comportamiento observado: entrada por URL, interaccion con vista Django, validacion de formulario, persistencia mediante modelo y retorno al listado. La entrega queda respaldada por documentacion MD/DOCX, diagramas PUML, pruebas automatizadas y evidencia de revision sobre la app publicada.
