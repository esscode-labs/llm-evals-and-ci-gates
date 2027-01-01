# Laboratorio 8: Códigos de salida de la barrera

Lección 08 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 11 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-08/` (las respuestas esperadas las usa solo la comprobación).

1. Lee las reglas y los códigos en el docstring de `gate.py`.
2. Completa `decide`; los escenarios son diez ejecuciones de versiones candidatas con excepciones y presupuestos.
3. Ejecuta `python -m checks lab-08`.

## Rómpelo a propósito

Cambia la fecha de una excepción al día anterior a `today` y comprueba que la barrera vuelve a fallar.

## Resultado esperado

La comprobación imprime `PASS lab-08`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-08
```

La solución de referencia está en `solutions/lab-08-gate-exit-codes/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
