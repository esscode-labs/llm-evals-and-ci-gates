# Laboratorio 4: Un conjunto de referencia de sesenta casos

Lección 04 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 11 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-04/` (las respuestas esperadas las usa solo la comprobación).

1. Lee `data/tickets.json` (el registro) y `data/fewshot.json` (los ejemplos que ve el bot).
2. Completa `coverage`, `missing_cells`, `duplicates`, `leaks` y `build_set`.
3. Ejecuta `python -m checks lab-04`.

## Rómpelo a propósito

Quita el filtro de fugas de `build_set` y cuenta cuántos casos filtrados entran en tu conjunto.

## Resultado esperado

La comprobación imprime `PASS lab-04`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-04
```

La solución de referencia está en `solutions/lab-04-sixty-case-set/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
