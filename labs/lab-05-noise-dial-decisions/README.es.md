# Laboratorio 5: Decisiones con el dial de ruido

Lección 05 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 10 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-05/` (las respuestas esperadas las usa solo la comprobación).

1. Lee las fórmulas en `noise.py`; los escenarios traen las tasas de aprobación de seis ejecuciones repetidas de tres versiones.
2. Completa `mean`, `stdev`, `interval`, `verdict`, `paired_verdict` y `runs_needed`.
3. Ejecuta `python -m checks lab-05`.

## Rómpelo a propósito

Compara dos ejecuciones de la misma versión con una sola repetición cada una y mira qué dice `verdict`.

## Resultado esperado

La comprobación imprime `PASS lab-05`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-05
```

La solución de referencia está en `solutions/lab-05-noise-dial-decisions/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
