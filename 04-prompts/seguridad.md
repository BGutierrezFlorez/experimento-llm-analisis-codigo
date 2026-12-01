# Seguridad

**Objetivo:** documentar el alcance de observaciones de seguridad y distinguir las afirmaciones del modelo de las comprobaciones realizadas.

- **Caso relacionado:** JS-001. La [captura 9](<../02-entorno/evidencias/Pantallazo 9.png>) conserva una afirmación del modelo sobre seguridad; la [captura 10](<../02-entorno/evidencias/Pantallazo 10.png>) muestra validación básica del correo. Véase [el registro de hallazgos](../05-resultados/JS-001-fallos-qwen.md).
- **Recuperación:** prompt no recuperado. Las capturas son evidencia de salida, no un resumen acreditado de una instrucción de seguridad.
- **Ejecución:** respuesta parcial visible; envío de un prompt específico no acreditado. La sesión posterior JAVA-001 solo recibió código y no se atribuye a esta categoría.
- **Límites:** la afirmación de seguridad no tiene respaldo experimental; la suite de la versión final del evaluador no acredita esa afirmación. La [plantilla QW-NEW-04](prompts-qwen.md#qw-new-04--seguridad) está documentada por separado y se ejecutó en `JS-001-QW-NEW-04-01`.
- **Pendiente:** recuperar la entrada y la sesión completas; mantener la afirmación limitada a lo observable mientras no haya evidencia adicional.

**JS-001-QW-NEW-04-01 — seguridad.** Qwen identificó límites de las guardas y los campos registrados, pero omitió el análisis de validación de correo y no fundamentó las severidades ni la garantía de entrega centralizada. Las pruebas locales acreditan el comportamiento del original, no vulnerabilidades de un despliegue. Evaluación cualitativa sin puntuación. [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evaluacion.md) y [plan previo del evaluador](../07-reproducibilidad/preparacion-JS-001-QW-NEW-04-01/plan-evaluacion.md).

**JS-003-QW-NEW-08-01 — seguridad.** Qwen identificó controles de entrada y esquema ausentes y pidió contexto del backend. Omitió el fallo de asincronía que impide alcanzar el parseo y las ramas de negocio. [Prompt efectivo](../07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/prompt.txt) y [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evaluacion.md).
