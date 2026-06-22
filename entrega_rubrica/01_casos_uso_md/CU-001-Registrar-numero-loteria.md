# CU-001: Registrar numero de loteria

## Especificacion

**Nombre:** Registrar numero de loteria  
**Actor principal:** Administrador del sistema  
**Nivel:** Objetivo de usuario  
**Proposito:** Permitir que el administrador registre un resultado oficial de loteria con sorteo, numero ganador, serie opcional, fecha y observaciones.  
**Disparador:** El administrador selecciona la opcion "Registrar" desde el modulo de resultados.  
**Precondicion:** La aplicacion Django se encuentra disponible y el administrador conoce el resultado oficial que desea registrar.  
**Postcondicion de exito:** El resultado queda persistido en la base de datos y aparece en el listado principal.  
**Postcondicion de falla:** No se crea ningun registro y el formulario conserva los datos validos con mensajes de error.

## Flujo basico

1. El administrador ingresa al modulo de gestion de resultados de loteria.
2. El sistema muestra el formulario de registro.
3. El administrador diligencia nombre del sorteo, numero ganador, serie opcional, fecha del sorteo y observaciones.
4. El administrador selecciona "Guardar resultado".
5. El sistema valida campos obligatorios, formato numerico y longitud del numero.
6. El sistema normaliza el numero a cuatro digitos y la serie a tres digitos cuando aplica.
7. El sistema verifica que no exista otro resultado con el mismo sorteo, fecha, numero y serie.
8. El sistema guarda el resultado.
9. El sistema redirige al listado y muestra mensaje de confirmacion.

## Flujos alternativos

**FA-1: Campos obligatorios incompletos**  
En el paso 5, si falta el nombre del sorteo, numero o fecha, el sistema rechaza el envio, muestra los errores del formulario y retorna al paso 3.

**FA-2: Numero o serie con formato invalido**  
En el paso 5, si el numero o la serie contienen letras o superan la longitud permitida, el sistema informa el error especifico y retorna al paso 3.

**FA-3: Resultado duplicado**  
En el paso 7, si ya existe un registro con el mismo sorteo, fecha, numero y serie, el sistema cancela la operacion, muestra un error general y retorna al paso 3.

## Reglas de negocio

- RN-001: El numero ganador debe almacenarse con cuatro digitos para conservar ceros a la izquierda.
- RN-002: La serie es opcional, pero si se informa debe contener solo digitos y maximo tres caracteres.
- RN-003: No se permiten resultados duplicados para la combinacion sorteo, fecha, numero y serie.
- RN-004: El sistema debe registrar automaticamente fecha de creacion y fecha de actualizacion.

## Criterios de aceptacion

- CA-001: Al enviar datos validos, se crea un registro de loteria.
- CA-002: Al registrar el numero `7`, se guarda como `0007`.
- CA-003: Al registrar una serie `5`, se guarda como `005`.
- CA-004: Al intentar duplicar un resultado, el sistema muestra un error y no persiste el registro.
- CA-005: Despues de registrar exitosamente, el usuario vuelve al listado.

## Trazabilidad tecnica

- Vista: `loteria.views.registrar_numero`
- Formulario: `loteria.forms.RegistroLoteriaForm`
- Modelo: `loteria.models.RegistroLoteria`
- Ruta: `loteria/registrar/`
- Template: `loteria/formulario.html`
- Tests: `loteria/tests/test_forms.py`, `loteria/tests/test_views.py`
- Diagrama de secuencia: `docs/diagramas/DS-001-Registrar-numero-loteria.puml`
