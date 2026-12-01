# Instrucciones de desarrollo — Codex y asistentes

Este registro no contiene entradas experimentales de Qwen; véase [prompts-qwen.md](prompts-qwen.md). Los IDs `DEV-*` son locales al inventario. Las citas son extractos literales de mensajes visibles, no prompts históricos completos de Codex. El contexto acredita que un asistente atendió esos encargos, pero no que se enviaran a Codex. La captura 11 muestra Codex y una comprobación de Node.js, no el mensaje que la originó.

## Fuentes

- **A:** conversación disponible, encargo «Evaluar el cumplimiento de los requisitos exactos solicitados por el revisor para aprobar el Issue #27» y su informe de auditoría.
- **B:** conversación disponible, encargo «identificar la copia principal» y su informe comparativo.
- **C:** conversación disponible, encargo «resolver los pendientes inmediatos» y su informe de ejecución.
- **D:** conversación disponible, encargo «preparar nuevas sesiones experimentales reproducibles» y su propuesta, no ejecutada en Ollama.
- **E:** [captura 11](<../02-entorno/evidencias/Pantallazo 11.png>) y [registro JS-001](../05-resultados/JS-001-prueba-ollama.md).

| ID y categoría | Objetivo e instrucción recuperada | Archivos relacionados | Ejecución y resultado | Fuente |
|---|---|---|---|---|
| DEV-01 · Auditoría de estructura | Revisar ambas copias. Extracto literal: «Compara los árboles de archivos.» | Árbol de trabajo; [inventario](../03-codigo-pruebas/inventario-pruebas.md). | Auditoría realizada: `D:` accesible; `E:` no disponible. No se pudo comparar entre unidades. | B |
| DEV-02 · Organización del proyecto | Restaurar la ruta reproducible. Extracto literal: «No sobrescribas archivos existentes.» | [Copia canónica](../03-codigo-pruebas/Java/JAVA-001-qwen-captura13/JavaHoraActual.java), [copia de origen](../03-codigo-pruebas/Java/JavaHoraActualFinal.java). | Restauración realizada con copia byte a byte; no fue una nueva ejecución del modelo. | C |
| DEV-03 · Validación de código | **Resumen, no prompt literal:** comprobar con Node.js la versión final del evaluador. | [Suite](../07-reproducibilidad/JS-001-final.test.cjs), [registro de ejecución](../05-resultados/JS-001-prueba-ollama.md). | Ejecución acreditada en el registro y la captura: 16 aprobadas, 0 fallidas, versión del evaluador. Prompt de Codex no recuperado. | E |
| DEV-04 · Verificación de evidencias | Identificar trazabilidad sin inferencias. Extracto literal: «No inventes correspondencias.» | [Índice](../05-resultados/indice-evidencias.md), [evaluaciones](../05-resultados/evaluaciones.csv). | Auditoría realizada; no se acreditó vínculo entre los IDs EXP solicitados y los casos. | A |
| DEV-05 · Corrección documental | Separar nuevas sesiones de registros históricos. Extracto literal: «No presentes los archivos como completamente recuperados si falta el contenido original.» | [Matriz](../05-resultados/matriz-trazabilidad.md), inventarios por categoría. | Documentación actualizada; se conservaron los estados parciales y pendientes. | C |
| DEV-06 · Integridad mediante SHA-256 | Cotejar copias Java y evidencia. Extracto literal: «Verifica que ambas copias tengan el mismo SHA-256.» | [Informe JAVA-001](../05-resultados/JAVA-001.md), [transcripción](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt). | Huellas verificadas. El bloque transcrito coincide con la fuente copiada salvo el CRLF final del bloque. | C |
| DEV-07 · Configuración de Git | Inspeccionar configuración, no cambiarla. Extractos literales: «Compara ramas, commits, remotos y cambios locales.» y «Comprueba los atributos Git efectivos.» | [`.gitattributes`](../.gitattributes), referencias y estado local. | Se inspeccionaron las referencias de `D:` y los atributos efectivos de evidencias; no se consultó el remoto ni se cambió la configuración. | B, C |
| DEV-08 · Diseño del protocolo experimental | Preparar sesiones independientes y repetibles. Extracto literal: «Identifícalos como nuevos prompts experimentales, todavía no ejecutados.» | [Catálogo Qwen](prompts-qwen.md), [guía](<../07-reproducibilidad/paso a paso.md>). | Diseño entregado; no hubo inferencia nueva. | D |
| DEV-09 · Preparación de pruebas | Definir mediciones antes de generar respuestas. Extracto literal: «Define criterios medibles para:»; **resumen del resto:** comprensión, errores y falsos positivos, compilación, función, optimización y seguridad. | [Matriz](../05-resultados/matriz-trazabilidad.md), [catálogo Qwen](prompts-qwen.md). | Rúbrica y comandos propuestos; no se repitieron pruebas ni se modificó la suite existente. | D |

### Encargo de evaluación para el Issue #27

**Resumen del encargo a Zed, no prompt experimental de Qwen.** El usuario pidió verificar la captura de `JAVA-001-QW-NEW-02-01`, analizar diagnósticos y falsos positivos, compilar original y propuesta sin corregirlos, probar dos fechas, extraer métricas, aplicar la rúbrica y vincular las evidencias. Extractos literales: «No ejecutar nuevamente Ollama.» y «No iniciar el tercer experimento.» Resultado: [evaluación independiente](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md) y [prompt efectivo de Qwen por separado](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/prompt.txt).

### Encargo de evaluación de optimización

**Resumen del encargo a Zed, no prompt experimental.** Verificar `JS-001-QW-NEW-03-01`, extraer métricas, evaluar cualitativamente la recomendación y comprobar el original con Node.js. Extractos: «No crees una propuesta de código ficticia atribuida al modelo.» y «No inventes puntuaciones.» Evidencia: [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evaluacion.md); por separado, [prompt efectivo](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/prompt.txt) de Qwen.

### Encargo de evaluación de seguridad

**Resumen del encargo a Zed, no prompt experimental.** Verificar `JS-001-QW-NEW-04-01`, extraer métricas, evaluar cualitativamente el diagnóstico y comprobar controles y registros del original con entradas sintéticas benignas. Extractos: «No asignes puntuaciones ni porcentajes» y «No declarar aprobado el Issue #27». Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evaluacion.md); por separado, el [prompt efectivo](../07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/prompt.txt) de Qwen.

### Encargo de evaluación de comprensión de JS-003

**Resumen del encargo a Zed, no prompt experimental.** Verificar la captura, puntuar los seis indicadores aprobados y contrastar la traza de Qwen con el arnés del evaluador. Extractos: «No repitas la inferencia.» y «No preparar todavía QW-NEW-06.» Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/evaluacion.md); por separado, el [prompt efectivo](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/prompt.txt) de Qwen.

**Pendiente:** recuperar una exportación de Codex que vincule las instrucciones completas, su destinatario y la sesión correspondiente. Los resultados documentados no sustituyen los mensajes faltantes.

## Evaluación de JS-003-QW-NEW-06-01

Encargo al evaluador de verificar la captura existente, aplicar la rúbrica congelada y extraer y probar la función literal con `fetch` simulado. Se registraron las métricas, las trazas y la puntuación de **4/5 (80 %)**. [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evaluacion.md) y [prompt efectivo](../07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/prompt.txt) de Qwen.

## Evaluación de JS-003-QW-NEW-07-01

Encargo al evaluador de verificar la captura y cotejar los metadatos del modelo con la sesión 06. Se aplicó el plan cualitativo, se comparó el bloque literal con el original usando `fetch` simulado y se ejecutaron ambos ejemplos por separado. [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evaluacion.md).

## Evaluación de JS-003-QW-NEW-08-01

Encargo al evaluador de contrastar cuatro hallazgos de seguridad con el código, la referencia sellada y pruebas con `fetch` simulado. Se aplicó el plan cualitativo y se registraron métricas y trazas. [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evaluacion.md).

## Evaluación de PY-001-QW-NEW-09-01

Encargo al evaluador de comprobar los sellos, aplicar los seis criterios de comprensión y contrastar el comportamiento de SQLite con una base temporal. [Evaluación independiente](../07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evaluacion.md) y [Prompt efectivo](../07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/prompt.txt) de Qwen.
