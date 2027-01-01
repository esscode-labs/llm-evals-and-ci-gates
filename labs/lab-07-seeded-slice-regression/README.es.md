# Laboratorio 7: Una regresión sembrada en un segmento

Lección 07 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 10 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-07/` (las respuestas esperadas las usa solo la comprobación).

1. Lee `data/baseline.json`, los resultados guardados de la versión buena.
2. Completa `rates`, `delta_report`, `regressed` y `verdict`; un candidato esconde una regresión en un tema.
3. Ejecuta `python -m checks lab-07`.

## Rómpelo a propósito

Sube `min_n` por encima del tamaño del segmento y mira cómo la regresión escondida desaparece del informe.

## Resultado esperado

La comprobación imprime `PASS lab-07`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-07
```

La solución de referencia está en `solutions/lab-07-seeded-slice-regression/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
