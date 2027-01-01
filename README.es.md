# Evaluaciones de LLM y barreras de calidad en CI: playground

Para usar con el curso. Datos sintéticos y una cadena ficticia (Brassmoor Supply, plomería y tornillería); nada de esto es una empresa, un repositorio, un modelo ni una referencia reales. Última revisión: enero de 2027.

Repositorio de práctica del curso sobre probar una app con LLM como se prueba el software: armar un conjunto de referencia, medir el ruido, calibrar un evaluador, guardar líneas base y conectar una barrera de calidad en CI que bloquea una versión mala y deja pasar una buena. Todos los laboratorios corren **sin conexión** con solo la biblioteca estándar de Python: sin red, sin servidor, sin clave y **sin modelo real**. El «modelo» es un stub: `brassmoor/bot.py` es un bot de soporte determinista con un dial de ruido con semilla y defectos que se pueden activar (un dato viejo, una respuesta demasiado larga, una frase omitida, una fuga, una llamada doble a una herramienta). Cada laboratorio es un pequeño conjunto de funciones que escribes tú (un comparador de ejecuciones, seis comprobaciones, una medida de acuerdo, un armador de conjuntos, una prueba de ruido, un calibrador de evaluador, un informe de regresión por segmento, una barrera, un verificador de trazas, un ejecutor de paquetes de ataque, un enmascarador); el último laboratorio es un proyecto final con conjunto de referencia, barrera, umbral del evaluador y memo de salida que califica un evaluador automático. pytest se usa solo para las pruebas de este repositorio.

Las reglas que usan las comprobaciones (por ejemplo: una respuesta aprueba cuando están todos los datos, no aparece nada prohibido y es lo bastante corta; una barrera falla de forma dura con un segmento bajo salvo que una persona responsable tenga una excepción vigente) son **reglas del curso** para que puedas probar tu código. Son decisiones didácticas, no estándares, y cada número de los datos es un ejemplo inventado y etiquetado.

## Empieza en 3 pasos

**GitHub Codespaces**
1. Pulsa «Use this template» y luego «Open in a codespace».
2. Espera a que se construya el contenedor (instala pytest solo).
3. En la terminal ejecuta `python -m checks all`. Deberías ver 12 líneas que empiezan con FAIL: los laboratorios aún no están hechos. Ese es el punto de partida.

**Local (Python 3.12 o superior)**
1. Clona el repositorio y abre la carpeta.
2. `python -m venv .venv`, actívalo y luego `pip install -r requirements.txt`.
3. Ejecuta `python -m checks all`.

## Cómo funciona

- `labs/lab-NN-slug/`: una carpeta por lección con un README (en inglés y en español) y el archivo de partida. Los comandos se ejecutan desde esta carpeta raíz.
- `brassmoor/bot.py`: el bot stub. `reply(case, run, noise, defects)` da una respuesta; un número `run` distinto es una tirada nueva de dados y los mismos argumentos dan siempre la misma respuesta.
- `data/`: el registro de tickets, los ejemplos few-shot, el conjunto y los anclajes del proyecto final, el paquete de ataques con versión y los fixtures que usan las comprobaciones (`data/fixtures/ev/lab-NN/`). Las respuestas esperadas están junto a los escenarios.
- `solutions/`: las soluciones de referencia. Ábrelas solo después de intentarlo.
- `checks/`: `python -m checks lab-03` imprime PASS o FAIL con una pista. `python -m checks all` comprueba todos los laboratorios. `--solutions` comprueba las soluciones de referencia. `checks/cap.py` es el evaluador automático del laboratorio 12.
- `tests/`: `pytest -q` prueba el repositorio en sí: los archivos de partida fallan con una pista, las soluciones pasan, el evaluador da 100 a la solución de referencia y castiga una barrera demasiado estricta o demasiado laxa.

## Laboratorios

| Lab | Lección | Carpeta | Escribes |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-run-twice-differ/` | `run_twice.py` |
| 02 | 2 | `labs/lab-02-six-deterministic-checks/` | `det_checks.py` |
| 03 | 3 | `labs/lab-03-agreement-on-ten/` | `agreement.py` |
| 04 | 4 | `labs/lab-04-sixty-case-set/` | `golden.py` |
| 05 | 5 | `labs/lab-05-noise-dial-decisions/` | `noise.py` |
| 06 | 6 | `labs/lab-06-calibrate-stub-judge/` | `calibrate.py` |
| 07 | 7 | `labs/lab-07-seeded-slice-regression/` | `regress.py` |
| 08 | 8 | `labs/lab-08-gate-exit-codes/` | `gate.py` |
| 09 | 9 | `labs/lab-09-catch-double-call/` | `trace_check.py` |
| 10 | 10 | `labs/lab-10-twenty-case-attack-pack/` | `attack_pack.py` |
| 11 | 11 | `labs/lab-11-scrub-synthetic-sample/` | `scrub.py` |
| 12 | 12 | `labs/lab-12-capstone/` | `golden.json`, `gate.json`, `judge.json`, `memo.md` |

## Límites honestos

- El bot es un falso. Un modelo real falla de más maneras y de formas menos ordenadas que estos cinco defectos, y su ruido no es un solo número.
- El laboratorio 5 usa una tabla pequeña de valores t (un intervalo del 95 %) y una comparación por pares con los mismos elementos. Con muy pocas ejecuciones el intervalo sigue siendo ancho y aproximado: un bootstrap o un conjunto más grande es la respuesta honesta. La lección lo dice.
- Los sesgos del evaluador stub están puestos a propósito para que los encuentres; un evaluador real tiene sesgos que debes medir igual.
- Las comprobaciones por patrones (laboratorios 2, 10 y 11) atrapan solo formas conocidas; un enmascarador o un paquete de ataques es un piso, no una garantía.
- Las unidades de las reglas de presupuesto son ejemplos etiquetados, no precios ni cantidades de tokens.
- Ningún laboratorio habla con un modelo, con un gestor de tareas ni con un servicio de CI. Los códigos de salida son valores que devuelve tu función.
