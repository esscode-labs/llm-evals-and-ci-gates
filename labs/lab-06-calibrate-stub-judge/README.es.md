# Laboratorio 6: Calibra un evaluador stub

Lección 06 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 10 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-06/` (las respuestas esperadas las usa solo la comprobación).

1. Lee los anclajes en `data/fixtures/ev/lab-06/scenarios.json`: puntuación humana, puntuación del evaluador y longitud de cada respuesta.
2. Completa `agreement`, `weighted_kappa`, `mean_offset`, `length_bias`, `order_flip_rate`, `best_threshold`, `threshold_accuracy` y `held_out_check`.
3. Ejecuta `python -m checks lab-06`.

## Rómpelo a propósito

Informa la exactitud del umbral con las mismas anclas con las que lo elegiste y compárala con el número de las anclas reservadas de `held_out_check`.

## Resultado esperado

La comprobación imprime `PASS lab-06`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-06
```

La solución de referencia está en `solutions/lab-06-calibrate-stub-judge/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
