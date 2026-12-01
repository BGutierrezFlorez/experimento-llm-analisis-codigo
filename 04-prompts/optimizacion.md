# Optimización y refactorización

**Objetivo:** evaluar cambios de código frente a criterios explícitos y al comportamiento esperado, sin confundir refactorización con una mejora de rendimiento medida.

- **JAVA-001 histórico:** el [informe](../05-resultados/JAVA-001.md#registro-anterior-del-experimento) menciona refactorización. Es un resumen temático histórico; el prompt literal no se recuperó y no se acredita el envío de un prompt separado de optimización.
- **JS-001:** la [captura 10](<../02-entorno/evidencias/Pantallazo 10.png>) muestra un bloque propuesto. Es evidencia parcial de salida; prompt no recuperado y envío de instrucciones de optimización no acreditado.
- **JAVA-001 posterior:** consta el envío literal de solo código en la [transcripción](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt), sin una instrucción explícita de optimización.

**Límites:** ni una propuesta de código ni una valoración de refactorización acreditan que se solicitara o midiera rendimiento. La [plantilla QW-NEW-03](prompts-qwen.md#qw-new-03--optimización) está documentada por separado y se ejecutó en `JS-001-QW-NEW-03-01`.

**Pendiente:** recuperar las instrucciones originales y, si se pidió optimizar, identificar el criterio y la evidencia de su evaluación.

**JS-001-QW-NEW-03-01 — optimización.** Qwen recomendó conservar el original: justificó mantener las guardas separadas y no alegó mejoras de rendimiento, pero omitió la tabla de equivalencia solicitada. No propuso código nuevo. Las pruebas del evaluador acreditan solo el original; valoración cualitativa sin puntuación. Véanse el [prompt efectivo](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/prompt.txt) y la [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evaluacion.md).

**JS-003-QW-NEW-07-01 — optimización.** Qwen recomendó conservar el original y reprodujo su código con finales LF. La decisión preserva el rechazo observado. Su explicación atribuye al original retornos que sus ejemplos solo imprimen. [Prompt efectivo](../07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/prompt.txt) y [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evaluacion.md).
