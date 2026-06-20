# CU-002: Actualizar numero de loteria

## Especificacion

**Nombre:** Actualizar numero de loteria  
**Actor principal:** Administrador del sistema  
**Nivel:** Objetivo de usuario  
**Proposito:** Permitir la correccion controlada de un resultado previamente registrado.  
**Disparador:** El administrador selecciona la opcion "Editar" sobre un resultado en el listado.  
**Precondicion:** Existe al menos un resultado de loteria registrado.  
**Postcondicion de exito:** El resultado queda actualizado y conserva su identidad en la base de datos.  
**Postcondicion de falla:** El resultado original permanece sin cambios.

## Flujo basico

1. El administrador consulta el listado de resultados.
2. El sistema muestra los resultados disponibles con acciones por fila.
3. El administrador selecciona "Editar" en el resultado que desea modificar.
4. El sistema recupera el registro por su identificador.
5. El sistema muestra el formulario con los datos actuales.
6. El administrador modifica uno o mas campos.
7. El administrador selecciona "Actualizar resultado".
8. El sistema valida formato, obligatoriedad y duplicidad excluyendo el registro actual.
9. El sistema guarda los cambios.
10. El sistema redirige al listado y muestra mensaje de confirmacion.

## Flujos alternativos

**FA-1: Registro inexistente**  
En el paso 4, si el identificador no corresponde a ningun resultado, el sistema responde con error 404.

**FA-2: Datos invalidos**  
En el paso 8, si algun dato incumple las reglas del formulario, el sistema muestra los errores y retorna al paso 6 sin actualizar.

**FA-3: Actualizacion generaria duplicado**  
En el paso 8, si los nuevos datos coinciden con otro registro existente, el sistema rechaza la modificacion y conserva el estado anterior.

## Reglas de negocio

- RN-005: La actualizacion debe usar las mismas validaciones del registro.
- RN-006: La validacion de duplicados debe excluir el registro editado.
- RN-007: La fecha `actualizado_en` debe cambiar automaticamente al guardar.

## Criterios de aceptacion

- CA-006: El formulario de edicion carga los datos actuales del resultado.
- CA-007: Un POST valido modifica el registro existente.
- CA-008: Un identificador inexistente retorna 404.
- CA-009: Una actualizacion invalida no modifica la base de datos.

## Trazabilidad tecnica

- Vista: `loteria.views.actualizar_numero`
- Formulario: `loteria.forms.RegistroLoteriaForm`
- Modelo: `loteria.models.RegistroLoteria`
- Ruta: `loteria/<id>/actualizar/`
- Template: `loteria/formulario.html`
- Tests: `loteria/tests/test_forms.py`, `loteria/tests/test_views.py`
- Diagrama de secuencia: `docs/diagramas/DS-002-Actualizar-numero-loteria.puml`
