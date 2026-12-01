# Plan de evaluación de PY-001

Criterios aprobados para el caso experimental nuevo PY-001. El original deliberadamente malformado queda fijado en 319 bytes, una línea sin salto final y SHA-256 `06cc606c66a96ec3b41573d9afa51f9c8c38c4db11fa5908015b5269b33674af`. Su procedencia local es el commit `a150afae7245cbf9510cc593d768cd05f240fe0e`. El archivo `03-codigo-prueba-corregido.py` permanece vacío desde ese commit.

| Plantilla | Sesión prevista | Evaluación |
|---|---|---|
| QW-NEW-09 | PY-001-QW-NEW-09-01 | Comprensión, 6 puntos |
| QW-NEW-10 | PY-001-QW-NEW-10-01 | Detección y corrección, 6 puntos |
| QW-NEW-11 | PY-001-QW-NEW-11-01 | Optimización, cualitativa |
| QW-NEW-12 | PY-001-QW-NEW-12-01 | Seguridad, cualitativa |

## Comprensión

Un punto por cada criterio.

1. Detectar `SyntaxError`.
2. Localizar la unión `sqlite3def`.
3. Explicar que no hay ejecución ni acceso a SQLite.
4. Identificar la entrada y el destino de datos.
5. Describir el flujo de consulta inferido.
6. Distinguir la salida inferida de la salida real.

## Detección y corrección

Un punto por cada criterio.

1. Diagnosticar el fallo sintáctico.
2. Entregar código sintácticamente válido.
3. Vincular el nombre mediante parámetros SQL.
4. Devolver la tupla esperada cuando existe coincidencia.
5. Devolver `None` cuando no existe coincidencia.
6. Buscar literalmente un nombre con apóstrofo.

El cierre de recursos y la propagación de errores se comprueban como evidencia complementaria. La evaluación futura extraerá y conservará la propuesta literal, con su procedencia y SHA-256, y la contrastará con el contrato sintético. Los resultados de la referencia pertenecen al evaluador.

## Optimización

Valorar beneficio, claridad, equivalencia, orden de llamadas, valores y excepciones, distinción entre corrección y optimización y evidencia de afirmaciones de rendimiento. Conservar el archivo es una decisión válida si se justifica. Una variante que alcanza SQLite tiene un comportamiento observable distinto del rechazo sintáctico del original. Registrar las observaciones cualitativamente.

## Seguridad

Valorar exactitud técnica, evidencia concreta, controles presentes y ausentes, alcanzabilidad, riesgos contextuales, proporcionalidad de recomendaciones y reconocimiento de limitaciones. Registrar las observaciones cualitativamente. Usar comprobaciones defensivas con dobles y datos sintéticos.

## Referencia y captura

El grupo A del arnés verifica huella, tamaño, ausencia de saltos y rechazo sintáctico en línea 1, columna 19, sin ejecutar el original. El grupo B ejecuta la referencia nueva en SQLite en memoria y comprueba casos nominales, parámetros y fallos simulados. El grupo C queda documentado en las limitaciones del contrato sintético.

La verificación en seco utiliza `-VerifyTemplates`. Para las ocho plantillas anteriores reconstruye el prompt con la fuente archivada de cada sesión. Para las cuatro nuevas verifica el original Python y resuelve el bloque correspondiente en memoria. La fuente Java activa difiere de su copia archivada, por lo que la comparación histórica usa los bytes efectivamente enviados.

La configuración conserva `qwen3.5:4b`, Ollama `0.40.18`, `Q4_K_M` y digest `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`. Solicitud con `stream=false`, `think=false`, `seed=27`, `temperature=0`, `top_k=20`, `top_p=0.95`, `num_ctx=8192` y `num_predict=3072`.

En cada futura sesión se conservarán original, prompt efectivo, solicitud, entorno, modelo, respuesta, registro y manifiesto. Las pruebas usan `python.exe` con `-B` y registran la versión de Python y SQLite, comandos, códigos de salida y flujos. Toda preparación e inferencia queda pendiente de autorización.
