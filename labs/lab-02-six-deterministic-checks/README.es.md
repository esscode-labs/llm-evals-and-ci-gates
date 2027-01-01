# Laboratorio 2: Seis comprobaciones deterministas

Lección 02 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 10 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-02/` (las respuestas esperadas las usa solo la comprobación).

1. Lee las seis reglas en el docstring de `det_checks.py`.
2. Completa las seis funciones de comprobación y `failed_checks`.
3. Ejecuta `python -m checks lab-02`.

## Rómpelo a propósito

Añade una séptima comprobación que falle toda respuesta con una letra no ASCII, pruébala con una respuesta que empiece con "Hello José" y anota a quién castigaría.

## Resultado esperado

La comprobación imprime `PASS lab-02`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-02
```

La solución de referencia está en `solutions/lab-02-six-deterministic-checks/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
