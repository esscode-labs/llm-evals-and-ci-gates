# Laboratorio 3: Acuerdo sobre diez respuestas

Lección 03 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 8 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-03/` (las respuestas esperadas las usa solo la comprobación).

1. Lee las fórmulas en el docstring de `agreement.py`.
2. Completa las cuatro funciones; los escenarios traen diez etiquetas de cada uno de dos evaluadores.
3. Ejecuta `python -m checks lab-03`.

## Rómpelo a propósito

Haz que el evaluador b etiquete todo como "ok" y observa que el acuerdo porcentual sigue alto mientras kappa cae.

## Resultado esperado

La comprobación imprime `PASS lab-03`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-03
```

La solución de referencia está en `solutions/lab-03-agreement-on-ten/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
