# Comprensión de código

**Objetivo:** evaluar si el modelo explica correctamente el flujo, los tipos y el resultado del código.

| Caso | Evidencia e instrucciones | Recuperación | Ejecución |
|---|---|---|---|
| JAVA-001 histórico | El [informe](../05-resultados/JAVA-001.md#registro-anterior-del-experimento) resume que se pidió comprender el código y explicar tipos, `parse()` y `format()`. No conserva la redacción. | Resumen temático histórico; prompt literal no recuperado. | Solicitud reportada; envío literal no acreditado. |
| JS-001 | El [informe](../05-resultados/JS-001.md) y la [captura 8](<../02-entorno/evidencias/Pantallazo 8.png>) muestran una explicación del flujo, no las instrucciones de entrada. | Prompt no recuperado. | Respuesta parcial visible; envío de instrucciones específicas no acreditado. |

**Límite:** el [prompt literal recuperado de la sesión posterior JAVA-001](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt#L3) se envió, pero solo contiene código Java y no se asigna a esta categoría. La [plantilla QW-NEW-01](prompts-qwen.md#qw-new-01--comprensión) se ejecutó en `JS-001-QW-NEW-01-01`; véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/evaluacion.md).

**Pendiente:** recuperar entradas originales y vincularlas con el código y la sesión correspondientes.

**JS-003-QW-NEW-05-01 — comprensión.** [prompt efectivo](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/prompt.txt) de `QW-NEW-05`, [respuesta original](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/respuesta.md) y [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/evaluacion.md). **2/6 (33,33 %)**: reconoce que `fetch` se invoca y devuelve una promesa, pero atribuye al original el flujo de una variante que solo espera `fetch`.

**PY-001-QW-NEW-09-01 — comprensión de Python.** **2/6 (33,33 %).** Identificó la entrada, el destino y el flujo inferido, pero omitió el rechazo sintáctico y atribuyó al original la ejecución de una consulta. [Prompt efectivo](../07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/prompt.txt) y [Evaluación independiente](../07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evaluacion.md).
