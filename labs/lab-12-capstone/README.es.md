# Laboratorio 12: Proyecto final, batería y memo de salida

Lección 12 del curso «Evaluaciones de LLM y barreras de calidad en CI: medir, calibrar y bloquear versiones malas». Unos 11 minutos de trabajo guiado; la construcción es tuya. Trabaja en esta carpeta; ejecuta los comandos desde la raíz del playground. Nada de esto habla con un servidor, con una red ni con un modelo real. Todos los datos son sintéticos (la cadena ficticia Brassmoor Supply).

## Tarea

Detrás del evaluador hay dos puntos de control stub del bot de soporte: el punto 1 está sano (solo el ruido normal) y el punto 2 lleva tres defectos que no se te cuentan. Tú decides si cada uno sale.

1. Abre `golden.json` y completa `cases`: ids de `data/pool.json`, al menos 6 por tema y con todos los temas y niveles cubiertos (laboratorio 4), y `repeats` (de 1 a 5). Casos por repeticiones no pasan de 240.
2. Abre `gate.json` y fija `min_pass` y `min_slice` a partir de lo que mediste del ruido (laboratorios 5 y 7): lo bastante altos para atrapar un segmento roto y lo bastante bajos para que una versión sana no se bloquee.
3. Abre `judge.json` y fija `threshold` con los anclajes de `data/capstone_anchors.json` (laboratorio 6).
4. Ejecuta `python -m checks lab-12` para ver tus tres puntuaciones. Los casos que fallan en el punto 2 no se imprimen: encuéntralos ejecutando tu propio conjunto.
5. Escribe `memo.md`: una sección `## Decision` con las líneas `cp1: ship` o `cp1: block` y `cp2: ship` o `cp2: block`; una sección `## Evidence` con al menos tres enlaces como `case:P-012` a casos que fallaron en el punto 2; una sección `## Limits` con al menos dos líneas con viñeta y el número de casos y de repeticiones. No afirmes certeza.

## Rómpelo a propósito

Pon `min_slice` en 0.99 y mira cómo aparecen las falsas alarmas en el punto sano. Luego ponlo en 0.1 y mira cómo los defectos se cuelan.

## Resultado esperado

La comprobación imprime `PASS lab-12` cuando las tres puntuaciones son 100 (defectos atrapados, falsas alarmas, memo).

## Compruébalo

```
python -m checks lab-12
```

Hay una solución de referencia en `solutions/lab-12-capstone/`: ábrela después de pasar. Los umbrales y los pesos son reglas del curso que puedes probar; son decisiones didácticas, no estándares.
