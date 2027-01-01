# Laboratorio 9: Atrapa la llamada doble

Lección 09 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 9 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-09/` (las respuestas esperadas las usa solo la comprobación).

1. Lee los seis códigos en el docstring de `trace_check.py`.
2. Completa `check_trace`; los escenarios son trazas del bot stub con defectos y sin ellos.
3. Ejecuta `python -m checks lab-09`.

## Rómpelo a propósito

Quita `max_steps` de la regla y pasa la traza con bucle: ¿qué dice ahora la comprobación?

## Resultado esperado

La comprobación imprime `PASS lab-09`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-09
```

La solución de referencia está en `solutions/lab-09-catch-double-call/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
