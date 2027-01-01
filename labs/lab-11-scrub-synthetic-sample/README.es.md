# Laboratorio 11: Oculta los datos de una muestra sintética

Lección 11 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 10 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-11/` (las respuestas esperadas las usa solo la comprobación).

1. Lee las reglas en el docstring de `scrub.py`; las filas del registro son sintéticas y llevan una marca de consentimiento.
2. Completa `scrub`, `leftover` y `candidates`.
3. Ejecuta `python -m checks lab-11`.

## Rómpelo a propósito

Oculta el texto "order B-99" y mira por qué un número de pedido corto sobrevive; anota qué cambiarías.

## Resultado esperado

La comprobación imprime `PASS lab-11`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-11
```

La solución de referencia está en `solutions/lab-11-scrub-synthetic-sample/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
