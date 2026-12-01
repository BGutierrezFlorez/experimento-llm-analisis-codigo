# Inventario de casos de prueba

Consulta el [índice de evidencias del Issue #27](../05-resultados/indice-evidencias.md) para ver los artefactos disponibles y el estado de verificación de JAVA-001, JS-001 y JAVA-002.

## JAVA-001 — Análisis de conversión y formato de fecha

- **JAVA-001-QW-NEW-02-01 (detección):** [fuente de captura](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java) con `2026-11-20` (la fuente actual tiene `2026-11-24`); [propuesta](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/propuesta-qwen.java) y [evaluación independiente](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md). La propuesta pasó ambos casos nominales con espacios; para `2031-03-05` solo se cambió el literal en una copia temporal.

- **Lenguaje:** Java.
- **Ruta descrita para el código evaluado:** `03-codigo-pruebas/Java/horaActual.java`.
- **Fuente activa:** [JavaHoraActual.java](Java/JavaHoraActual.java), con `2026-11-24`. No es el [original archivado](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java) con `2026-11-20`; no se ha confirmado su correspondencia con la ruta histórica `horaActual.java`.
- **Tareas solicitadas al modelo:** comprensión, detección de errores, explicación de tipos, explicación de `parse()` y `format()`, casos de prueba, refactorización, apuntes y autoevaluación.
- **Estado de evaluación:** valoraciones humanas orientativas documentadas.
- **Informe:** [`../05-resultados/JAVA-001.md`](../05-resultados/JAVA-001.md).
- **Sesión de solo código con Ollama:** [transcripción íntegra](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt) con prompt y respuesta verificados. El original compiló con una advertencia y produjo una salida incorrecta. La [propuesta de Qwen](Java/JAVA-001-qwen-captura13/JavaHoraActual.java) falló al compilar. La [corrección independiente del evaluador](Java/JavaHoraActualEvaluadorOllama.java) produjo `20-11-2026`.
- **Registro anterior:** la [corrección histórica del evaluador en `2cc54a6`](https://github.com/BGutierrezFlorez/experimento-llm-analisis-codigo/blob/2cc54a621861cfab1646ec5ad827ef7e70e79f77/03-codigo-pruebas/Java/JavaHoraActualCorrecciones.java) también produjo la fecha fija esperada. Los archivos locales [JavaHoraActualCorrecciones.java](Java/JavaHoraActualCorrecciones.java) y [JavaHoraActualFinal.java](Java/JavaHoraActualFinal.java) son aliases byte a byte de la [propuesta histórica defectuosa](Java/JAVA-001-qwen-captura13/JavaHoraActual.java), no correcciones validadas ni la propuesta estructurada. La revisión homónima `2cc54a6` sí corresponde a la corrección histórica del evaluador, distinta de la corrección independiente `JavaHoraActualEvaluadorOllama.java` de la sesión de solo código. El prompt, la respuesta y la correspondencia del código histórico siguen pendientes. El bloque literal del informe y la rama de fecha inválida siguen sin ejecutar.

## JS-001 — Registro de usuarios

- **Lenguaje:** JavaScript.
- **Código evaluado:** [JS-001 — Registro de usuarios.js](<javascript/JS-001 — Registro de usuarios.js>).
- **Aspectos evaluados según la síntesis disponible:** comprensión del flujo nominal, creación y retorno del objeto, interpretación de `console.log` y alcance de las validaciones.
- **Estado de evaluación:** valoración cualitativa y preliminar; prompt y respuesta original completos pendientes.
- **Informe:** [`../05-resultados/JS-001.md`](../05-resultados/JS-001.md).
- **Propuesta visible:** [capturas 8–10 enlazadas desde el índice](../05-resultados/indice-evidencias.md#js-001--registro-de-usuarios). La captura 10 coincide visualmente con el [archivo modificado](<javascript/JS-001 __ Registro de usuarios_modificado.js>), probado con una sonda de Node.js. El juego anterior de imágenes sigue pendiente de recuperación.
- **Versión final del evaluador:** [archivo final](<javascript/JS-001 __ Registro de usuarios_final.js>) con 16 pruebas aprobadas en Node.js, corroboradas por la [captura 11](<../02-entorno/evidencias/Pantallazo 11.png>). [Registro de ejecución](../05-resultados/JS-001-prueba-ollama.md) · [Hallazgos y atribución](../05-resultados/JS-001-fallos-qwen.md)
- **Estado:** parcial. La versión final está verificada. Quedan pendientes el prompt literal, la respuesta completa y la identificación de la sesión y del modelo.

## JAVA-002 — Identidad pendiente

El [informe JAVA-002](../05-resultados/JAVA-002.md) está vacío. Aún se desconoce el código evaluado y faltan el prompt, la respuesta, la propuesta y los registros de pruebas.

## JS-003 — Procesamiento asíncrono de pedidos

La [fuente activa](javascript/JS-003-codigo-pruebas.js) coincide byte a byte con el [original archivado](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/codigo-original.js). La sesión de comprensión `JS-003-QW-NEW-05-01` está ejecutada y evaluada: **2/6 (33,33 %)**: reconoce que `fetch` se invoca y devuelve una promesa, pero atribuye al original el flujo de una variante que solo espera `fetch`. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/evaluacion.md). Véanse el [manifiesto de captura](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/manifiesto-sha256.txt) y el [plan y rúbricas del evaluador](../07-reproducibilidad/preparacion-JS-003/plan-evaluacion.md). Las pruebas de referencia son locales y simuladas; no son resultados de Qwen. La sesión de detección y corrección de errores `JS-003-QW-NEW-06-01` obtuvo **4/5 (80 %)**. La propuesta literal superó ambos casos nominales con `fetch` simulado. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evaluacion.md).

## Ejemplos sin asignación experimental confirmada

| Archivo | Estado |
|---|---|
| [GeneradorReporte.java](Java/GeneradorReporte.java) | Ejemplo de generación CSV. Su relación con JAVA-002 queda por confirmar. |
| [03-codigo-prueba.py](Python/03-codigo-prueba.py) y [marcador de variante](Python/03-codigo-prueba-corregido.py) | Ejemplo auxiliar sin ID experimental confirmado. El marcador está vacío y no acredita una corrección. |

### JS-001-QW-NEW-03-01 — Optimización

[Original archivado](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/codigo-original.js), idéntico al de comprensión. Qwen recomendó conservarlo. `node --check` pasó, y la llamada incluida y los cinco casos se verificaron sobre ese original, sin variante. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evaluacion.md).

### JS-001-QW-NEW-04-01 — Seguridad

[Original archivado](../07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/codigo-original.js), idéntico a comprensión y optimización. Se comprobó sintaxis, se ejecutó el comprobador previsto y se contrastaron 23 casos sintéticos complementarios sin alterar la fuente. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evaluacion.md).

La sesión de optimización `JS-003-QW-NEW-07-01` está evaluada cualitativamente. El original y el bloque de Qwen se rechazaron con `TypeError` antes de llamar a `json` del doble. [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evaluacion.md).

La sesión de seguridad `JS-003-QW-NEW-08-01` está evaluada cualitativamente. [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evaluacion.md).

## PY-001 · Primera sesión de Python

PY-001 es un caso experimental nuevo basado en un artefacto histórico. La documentación local carece de una inferencia histórica recuperada. La sesión `PY-001-QW-NEW-09-01` obtuvo **2/6 (33,33 %)**. El original se rechaza al analizar su sintaxis y el marcador corregido histórico permanece vacío. [Evaluación independiente](../07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evaluacion.md).

La sesión cualitativa de seguridad `PY-001-QW-NEW-12-01` quedó evaluada. [Evaluación independiente](../07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evaluacion.md) · [Manifiesto](../07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/manifiesto-evaluacion-sha256.txt)

Consulta el [catálogo de nomenclatura experimental](catalogo-nomenclatura.md).
