# Detección de errores

**Objetivo:** distinguir diagnósticos del modelo de fallos de compilación o comportamiento acreditados.

| Caso | Evidencia e instrucciones | Recuperación | Ejecución |
|---|---|---|---|
| JAVA-001 histórico | El [informe](../05-resultados/JAVA-001.md#registro-anterior-del-experimento) enumera detección de errores y análisis de casos de prueba. No conserva las instrucciones literales. | Resumen temático histórico; prompt literal no recuperado. | Solicitud reportada; envío literal no acreditado. |
| JS-001 | Las [capturas 8–9 y el análisis](../05-resultados/JS-001-fallos-qwen.md) conservan diagnósticos, no el texto enviado. | Prompt no recuperado. | Respuesta parcial visible; envío de una instrucción específica no acreditado. |
| JAVA-001-QW-NEW-02-01 | [Prompt efectivo](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/prompt.txt) de `QW-NEW-02`. | Literal archivado y cotejado con la solicitud. | Completada; [evaluación independiente](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md). |
| JS-003-QW-NEW-06-01 | [prompt efectivo](../07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/prompt.txt) de `QW-NEW-06`. | Literal archivado y cotejado con la solicitud. | Completada y evaluada con **4/5 (80 %)**. [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evaluacion.md). |

**Límite:** el diagnóstico de la [sesión posterior JAVA-001](../05-resultados/JAVA-001.md#nueva-sesión-de-qwen-con-ollama) respondió a una entrada literal de solo código, no a instrucciones recuperadas para esta categoría. La [plantilla QW-NEW-02](prompts-qwen.md#qw-new-02--detección-de-errores) se ejecutó por separado en la sesión indicada.

**Pendiente:** recuperar los prompts y comprobar qué versión de código se envió, especialmente ante la discrepancia de JS-001 con el original local.
