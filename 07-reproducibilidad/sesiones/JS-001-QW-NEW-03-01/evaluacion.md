# JS-001-QW-NEW-03-01 — Evaluación cualitativa de optimización (Issue #27)

## Integridad y configuración

Las 8 entradas del [manifiesto de captura](manifiesto-sha256.txt) coinciden con sus SHA-256. El [original archivado](codigo-original.js), SHA-256 `c9359363e85fd1b509e65463b60260d0fc34ff5720634186e04cb32827ff4c3b`, coincide byte a byte con la captura de comprensión (`JS-001-QW-NEW-01-01`). El [prompt efectivo](prompt.txt) coincide byte a byte con el preliminar y, como texto, con `solicitud.json.prompt`. La [respuesta Markdown](respuesta.md) coincide exactamente con el campo `response` de [respuesta.json](respuesta.json).

Modelo `qwen3.5:4b`; digest registrado `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`; cliente y servidor Ollama `0.40.18`. Solicitud `QW-NEW-03`: `temperature=0`, `seed=27`, `top_k=20`, `top_p=0.95`, `num_ctx=8192`, `num_predict=3072`, `think=false`, `stream=false`. [Ejecución](ejecucion.json): HTTP `200`, `done=true`, `done_reason=stop`, en concordancia con la respuesta para los campos compartidos. `entorno.json` describe el estado previo, no el desenlace. No se reconsultó ni se volvió a ejecutar Ollama.

## Rendimiento de la inferencia archivada

| Campo | Valor bruto | Conversión o tasa |
|---|---:|---:|
| `total_duration` | 70049605000 ns | 70,049605000 s |
| `load_duration` | 10137293700 ns | 10,137293700 s |
| `prompt_eval_count` | 302 tokens | — |
| `prompt_eval_duration` | 14685906000 ns | 14,685906000 s |
| `eval_count` | 264 tokens | — |
| `eval_duration` | 45183788000 ns | 45,183788000 s |
| Entrada | 302 / 14,685906000 | 20,5639 tokens/s |
| Salida | 264 / 45,183788000 | 5,8428 tokens/s |

El intervalo de `ejecucion.json` va de `2026-11-27T12:45:16.3655448Z` a `2026-11-27T12:46:26.6691116Z`: **70,3035668 s** de tiempo transcurrido, frente a **70,049605 s** reportados por Ollama. No se atribuye la diferencia a una causa no medida. Las tasas dividen el recuento por la duración de su fase; no son medidas de rendimiento del código JavaScript.

## Evaluación de la respuesta

Se aplican exclusivamente los criterios publicados: **beneficio concreto, claridad y equivalencia observable**. No hay puntuación ni porcentaje.

| Aspecto | Evidencia literal y juicio |
|---|---|
| Decisión y beneficio concreto | «Conservar el código original.» Rechaza cambios estructurales sin beneficio claro; era una opción autorizada. No introduce modificaciones innecesarias. |
| Claridad | «La separación de las dos reglas de negocio (nombre vacío vs. edad menor)» explica por qué mantener guardas separadas y retornos tempranos facilita seguir el flujo. |
| Equivalencia observable | «podría oscurecer el orden de ejecución o requerir cambios en la coerción de tipos». El riesgo es pertinente si se cambia la precedencia o se añade conversión o validación estricta. No toda simplificación implica esos cambios. No se especifican trazas por caso. |
| Rendimiento | No afirma mejoras de velocidad ni haber ejecutado pruebas. No hay una optimización de rendimiento implementada o medida. |
| Formato de comprobación | «no se entrega […] una tabla de equivalencia de casos específicos». **Incumplimiento real:** la tabla y los cinco casos se pedían aunque se recomendara conservar el original. |
| Bloque modificado | La ausencia es válida: «bloque JavaScript si procede». No hay propuesta del modelo que compilar o comparar. |

**Observación opcional del evaluador, no propuesta de Qwen:** el literal podría abreviarse a `const usuario = { nombre, edad, correo };` sin cambiar las claves, su orden ni los valores leídos de los parámetros. El modelo no menciona esa posibilidad, pero no tenía obligación de proponer un cambio. No se creó ni se ejecutó una variante abreviada. La respuesta es razonable en su decisión, pero incompleta en la justificación comprobable de equivalencia por casos.

## Comportamiento del original

[Comandos exactos, rutas, códigos de salida y huellas de copias temporales](evidencias-ejecucion/comandos.json). `node --version` reportó **v26.13.1**. `node --check` se ejecutó sobre el archivo archivado. El comprobador existente se copió sin cambios a un directorio temporal junto a una copia byte a byte del original archivado, porque resuelve la fuente respecto de su propio directorio. Se ejecutó **sin argumento de propuesta**. Los tres comandos devolvieron `0` y `stderr` vacío. [Traza observada](evidencias-ejecucion/comportamiento.stdout.txt).

Por lectura, la primera guarda compara `nombre === ""`; si coincide, registra el mensaje y retorna `undefined` antes de evaluar la edad. La siguiente guarda compara `edad < 18` y retorna temprano si se cumple. La comparación relacional convierte la cadena `"20"` para comparar, pero no reasigna `edad`: el objeto conserva la cadena. En éxito se crea, registra y retorna el objeto.

Correo constante: `carlos@email.com` (`string`). En los éxitos de la tabla, `U(n, e)` representa `{ nombre: n, edad: e, correo: "carlos@email.com" }`; `nombre` es `string` y el tipo de `edad` es el indicado. Cada fila emite una sola llamada, con los argumentos en el orden mostrado. Esperado por lectura y observado en la traza coinciden en las seis filas; no hubo excepciones de carga ni de llamada.

| Llamada | Argumentos de `console.log`, esperados y observados | Retorno esperado y observado |
|---|---|---|
| Ejemplo incorporado: Carlos, 20 (`number`) | `["Usuario registrado:", U("Carlos", 20)]` | `U("Carlos", 20)` (`object`) en la evaluación de la llamada final |
| Carlos, 20 (`number`) | `["Usuario registrado:", U("Carlos", 20)]` | `U("Carlos", 20)` (`object`) |
| Carlos, 18 (`number`) | `["Usuario registrado:", U("Carlos", 18)]` | `U("Carlos", 18)` (`object`) |
| Nombre vacío (`string`), 20 (`number`) | `["El nombre es obligatorio"]` | `undefined` |
| Carlos, 17 (`number`) | `["El usuario debe ser mayor de edad"]` | `undefined` |
| Carlos, `"20"` (`string`) | `["Usuario registrado:", U("Carlos", "20")]` | `U("Carlos", "20")` (`object`) |

## Alcance y conservación

Estas pruebas acreditan el programa original que Qwen recomendó conservar, no una optimización implementada ni una comparación del original consigo mismo. Se inspecciona la precedencia de guardas por lectura; los cinco casos por sí solos no prueban todas las combinaciones, ni equivalencia universal ni rendimiento. Esta sesión se distingue de `JS-001-QW-NEW-01-01` (comprensión) y del registro histórico parcial y sus pruebas sobre variantes del evaluador. [Manifiesto independiente de evaluación](manifiesto-evaluacion-sha256.txt). El manifiesto original y las evidencias anteriores se conservan sin cambios.
