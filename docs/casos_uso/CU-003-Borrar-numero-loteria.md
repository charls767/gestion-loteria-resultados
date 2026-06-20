# CU-003: Borrar numero de loteria

## Especificacion

**Nombre:** Borrar numero de loteria  
**Actor principal:** Administrador del sistema  
**Nivel:** Objetivo de usuario  
**Proposito:** Permitir la eliminacion confirmada de un resultado registrado por error o que ya no debe permanecer en el historial.  
**Disparador:** El administrador selecciona la opcion "Borrar" sobre un resultado del listado.  
**Precondicion:** Existe al menos un resultado registrado.  
**Postcondicion de exito:** El resultado se elimina de la base de datos y deja de aparecer en el listado.  
**Postcondicion de falla:** El resultado permanece sin cambios.

## Flujo basico

1. El administrador consulta el listado de resultados.
2. El sistema muestra los resultados y las acciones disponibles.
3. El administrador selecciona "Borrar" sobre el resultado requerido.
4. El sistema recupera el registro por su identificador.
5. El sistema muestra una pantalla de confirmacion con sorteo, numero, fecha y serie cuando aplica.
6. El administrador selecciona "Confirmar borrado".
7. El sistema elimina el resultado.
8. El sistema redirige al listado y muestra mensaje de confirmacion.

## Flujos alternativos

**FA-1: Registro inexistente**  
En el paso 4, si el identificador no existe, el sistema responde con error 404.

**FA-2: Cancelacion del borrado**  
En el paso 6, si el administrador selecciona "Cancelar", el sistema retorna al listado sin eliminar el registro.

## Reglas de negocio

- RN-008: La eliminacion solo debe ejecutarse mediante una solicitud POST confirmada.
- RN-009: La vista GET de borrado solo presenta la confirmacion y no altera datos.
- RN-010: El sistema debe informar el resultado de la eliminacion mediante mensaje de usuario.

## Criterios de aceptacion

- CA-010: El GET de borrado muestra una pantalla de confirmacion.
- CA-011: El GET de borrado no elimina datos.
- CA-012: El POST de borrado elimina el registro.
- CA-013: Tras borrar, el usuario vuelve al listado.

## Trazabilidad tecnica

- Vista: `loteria.views.borrar_numero`
- Modelo: `loteria.models.RegistroLoteria`
- Ruta: `loteria/<id>/borrar/`
- Template: `loteria/confirmar_borrar.html`
- Tests: `loteria/tests/test_views.py`
- Diagrama de secuencia: `docs/diagramas/DS-003-Borrar-numero-loteria.puml`
