# Laboratorio 1: Ejecuta dos veces y mira la diferencia

Lección 01 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 9 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-01/` (las respuestas esperadas las usa solo la comprobación).

1. Lee `brassmoor/bot.py`: `reply(case, run, noise)` es el bot stub y un número `run` nuevo es una tirada nueva de dados.
2. Completa `differing`, `flip_rate` y `run_rates` en `run_twice.py`.
3. Ejecuta `python -m checks lab-01`.

## Rómpelo a propósito

Llama a `flip_rate(ids, 0.0)` y luego a `flip_rate(ids, 0.3)` y explica por qué el primero es cero.

## Resultado esperado

La comprobación imprime `PASS lab-01`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-01
```

La solución de referencia está en `solutions/lab-01-run-twice-differ/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
