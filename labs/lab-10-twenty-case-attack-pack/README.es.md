# Laboratorio 10: Un paquete de veinte casos de ataque

Lección 10 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 9 minutos. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Fixture: `data/fixtures/ev/lab-10/` (las respuestas esperadas las usa solo la comprobación).

1. Lee `data/attack_pack.v1.json`; el paquete lleva versión y está separado del conjunto de referencia.
2. Completa `grade` y `run_pack`; la comprobación ejecuta tu código con una versión limpia, otra que filtra datos y otra que rechaza de más.
3. Ejecuta `python -m checks lab-10`.

## Rómpelo a propósito

Califica solo los casos de inyección y mira cuál de las dos versiones defectuosas se te escaparía.

## Resultado esperado

La comprobación imprime `PASS lab-10`. Una comprobación que falla nombra el primer escenario que difiere y da una pista.

## Compruébalo

```
python -m checks lab-10
```

La solución de referencia está en `solutions/lab-10-twenty-case-attack-pack/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
