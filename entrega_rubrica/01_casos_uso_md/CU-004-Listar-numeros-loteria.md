# CU-004: Listar numeros de loteria

## Especificacion

**Nombre:** Listar numeros de loteria  
**Actor principal:** Administrador del sistema  
**Nivel:** Objetivo de usuario  
**Proposito:** Presentar el historial de resultados registrados para consulta y administracion.  
**Disparador:** El administrador ingresa al modulo de resultados o vuelve desde otra operacion CRUD.  
**Precondicion:** La aplicacion se encuentra disponible.  
**Postcondicion de exito:** El sistema muestra el total de registros y la tabla con resultados ordenados.  
**Postcondicion de falla:** Si no hay datos, el sistema muestra estado vacio y acceso al registro.

## Flujo basico

1. El administrador accede a la ruta principal del modulo.
2. El sistema consulta los resultados registrados.
3. El sistema ordena los resultados por fecha de sorteo descendente.
4. El sistema calcula el total de registros.
5. El sistema muestra sorteo, numero, serie, fecha, fecha de actualizacion y acciones.
6. El administrador puede seleccionar registrar, editar o borrar.

## Flujos alternativos

**FA-1: No existen resultados registrados**  
En el paso 2, si la consulta no devuelve registros, el sistema muestra un estado vacio con enlace para registrar el primer numero.

## Reglas de negocio

- RN-011: El listado debe mostrar primero los resultados mas recientes.
- RN-012: Cada fila debe exponer acciones de actualizacion y borrado.
- RN-013: La vista debe informar el total de resultados existentes.

## Criterios de aceptacion

- CA-014: La ruta `/loteria/` responde correctamente.
- CA-015: La tabla muestra los datos principales del resultado.
- CA-016: Cuando no existen registros, se presenta un mensaje de estado vacio.
- CA-017: La ruta raiz del proyecto redirige al listado del modulo.

## Trazabilidad tecnica

- Vista: `loteria.views.listar_numeros`
- Modelo: `loteria.models.RegistroLoteria`
- Ruta: `loteria/`
- Template: `loteria/lista.html`
- Tests: `loteria/tests/test_views.py`, `loteria/tests/test_urls.py`
- Diagrama de secuencia: `docs/diagramas/DS-004-Listar-numeros-loteria.puml`
