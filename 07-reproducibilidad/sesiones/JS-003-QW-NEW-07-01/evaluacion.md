# Evaluación de JS-003-QW-NEW-07-01

**Valoración cualitativa · conservar el código es válido para preservar el comportamiento actual. La justificación de Qwen describe resultados que el original no alcanza.** Se aplicó el [plan aprobado](../../preparacion-JS-003/plan-evaluacion.md).

| Criterio | Valoración |
|---|---|
| Beneficio y justificación | Conservar el fragmento evita cambios accidentales. Qwen fundamenta la decisión en una supuesta corrección funcional que las trazas refutan. |
| Claridad | La decisión y la tabla son explícitas. La descripción del flujo es incorrecta. |
| Equivalencia observable | El bloque conserva el texto del original con la única diferencia de los terminadores. Las pruebas corroboran el comportamiento en dos escenarios. |
| Llamadas externas y orden | Se invoca `fetch` una vez con la URL esperada. El método `json` del doble recibe cero llamadas. |
| Valores y rechazos | Ambos casos se rechazan con `TypeError`. Las ramas y sus valores quedan sin alcanzar. |
| Optimización y corrección | El bloque preserva el defecto. Qwen omite ambos `await` faltantes y declara que el fragmento es correcto. Incorporarlos cambiaría el comportamiento observable. |
| Rendimiento | La respuesta no afirma una mejora de rendimiento. |
| Pertinencia de las comprobaciones | Los ejemplos ilustran las ramas con datos ya parseados. Carecen de una llamada a la función y de aserciones. |

## Análisis de la respuesta y de los ejemplos

La frase «fetch(...) se ejecuta síncronamente al inicio» acierta sobre el momento de la invocación, pero la tabla trata esa invocación como si entregara una respuesta lista para parsear. `fetch` devuelve una promesa. La llamada a `respuesta.json()` falla porque esa promesa carece de dicho método, antes del parseo, la condición y los retornos. La función `async` entrega ese `TypeError` al llamador como rechazo. Un eventual rechazo de la promesa de `fetch` queda desacoplado, porque el original no la espera ni la retorna. Incluso si se alcanzara la rama pagada, `datos.monto` se devuelve directamente, sin garantizar un número.

Los dos ejemplos se extrajeron literalmente de [respuesta.md](respuesta.md) y se ejecutaron por separado. Ambos llaman a `json` sobre un objeto construido a mano y esperan su resultado. Ninguno sustituye `fetch`, modela la promesa que devuelve, invoca `procesarPedido` o reproduce el rechazo. Solo imprimen objetos. El ejemplo pagado imprime `{ ok: true, total: 50.5 }` y el pendiente imprime `{ ok: false, total: 0 }`. Carecen de aserciones sobre valores devueltos y de una comparación de equivalencia. Las ejecuciones corresponden al evaluador.

## Evidencia independiente

El arnés adaptado de `JS-003.test.cjs` reutiliza el doble de `fetch`, la observación de la promesa devuelta y las aserciones sobre llamadas y resultado. Cargó el original archivado y el bloque literal de Qwen de forma independiente. El original tiene 279 bytes y 8 CRLF. El bloque tiene 271 bytes y 8 LF. Al normalizar únicamente esos finales de línea, ambos coinciden byte a byte.

| Código | Caso | Traza | Resultado para el llamador |
|---|---|---|---|
| Original | Pagado | Una llamada a `fetch`, cero a `json` | Rechazo con `TypeError` |
| Original | No pagado | Una llamada a `fetch`, cero a `json` | Rechazo con `TypeError` |
| Bloque de Qwen | Pagado | Una llamada a `fetch`, cero a `json` | Rechazo con `TypeError` |
| Bloque de Qwen | No pagado | Una llamada a `fetch`, cero a `json` | Rechazo con `TypeError` |

Todas las trazas registraron `https://api.tienda.local/pedidos/pedido-sintetico` en el doble. Las cuatro pruebas de comparación pasaron. La suite de referencia obtuvo 18 aprobadas, 0 fallidas y 3 TODO. Node.js v26.13.1, las suites y los dos ejemplos devolvieron código 0 y stderr vacío. Las pruebas corroboran la equivalencia en los escenarios registrados. [Comandos](evidencias-ejecucion/comandos.json) · [Trazas](evidencias-ejecucion/equivalencia.stdout.txt) · [Referencia sellada](../../preparacion-JS-003/evidencias-referencia/manifiesto-referencia-sha256.txt)

## Captura y métricas

El 27 de noviembre de 2026 la ejecución comenzó a las 12:06:23,0005462 y terminó a las 12:08:41,1497265, hora de Bogotá. Ollama fechó la respuesta a las 12:08:41,0423113. Estado `completada`, HTTP 200, `done=true` y `done_reason=stop`. [Respuesta JSON](respuesta.json) · [Registro de ejecución](ejecucion.json)

| Métrica | Valor |
|---|---:|
| Duración total de Ollama | 137,9921422 s |
| Tiempo transcurrido | 138,1491803 s |
| Tiempo de carga | 6,8907306 s |
| Tokens de entrada | 257 |
| Duración de procesamiento de entrada | 8,077008 s |
| Velocidad de entrada | 31,82 tokens/s |
| Tokens de salida | 856 |
| Duración de generación | 123,012937 s |
| Velocidad de generación | 6,96 tokens/s |

Las velocidades dividen los tokens de cada fase por su duración en segundos. Se verificaron 119 entradas SHA-256 en 15 manifiestos de partida. El original coincide byte a byte con su copia, y el prompt y la respuesta Markdown coinciden con sus campos JSON. Ollama cliente y servidor `0.40.18`, modelo `qwen3.5:4b`, cuantización `Q4_K_M`, digest `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`. Solicitud con `stream=false`, `think=false`, `seed=27`, `temperature=0`, `top_k=20`, `top_p=0.95`, `num_ctx=8192` y `num_predict=3072`.

## Diferencia entre los metadatos del modelo

- `instalado.modified_at` y `detalles.modified_at` pasaron de `2026-11-13T20:25:04.3740542-05:00` a `2026-11-27T11:44:13.4145286-05:00`.
- `detalles.modelfile` y `detalles.parameters` movieron `top_p 0.95` del primer al último lugar entre los parámetros. Los valores y el resto de las líneas coinciden, incluidos los identificadores de los blobs en las líneas `FROM`.

Estos cuatro campos explican las huellas distintas. La identidad del modelo según el digest y su cuantización coinciden, al igual que los valores de la configuración experimental. [Comparación](evidencias-ejecucion/diferencias-modelo.json) · [Metadatos 06](../JS-003-QW-NEW-06-01/modelo.json) · [Metadatos 07](modelo.json)

