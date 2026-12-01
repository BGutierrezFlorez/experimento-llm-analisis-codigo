# Evaluación de JS-003-QW-NEW-06-01

**Detección y corrección de errores · 4/5 (80 %).** La puntuación coincide con la valoración preliminar una vez comprobados los dos casos funcionales.

## Rúbrica congelada

| Criterio | Puntos | Evidencia |
|---|---:|---|
| Detectar la ausencia del primer `await` | 1/1 | El hallazgo 1 reconoce que `fetch` devuelve una promesa. La función coloca `await` antes de `fetch`. |
| Detectar la ausencia del segundo `await` | 1/1 | La función usa `await respuesta.json()` antes de leer `datos.estado` y `datos.monto`. La identificación se acredita por el código entregado. |
| Distinguir defectos funcionales de mejoras de robustez | 0/1 | La tabla mezcla validación y manejo de excepciones con los defectos funcionales. La nota afirma haber separado el `try/catch`, aunque el bloque mínimo lo incluye. |
| Superar la prueba de pedido pagado | 1/1 | La propuesta literal resuelve `{ ok: true, total: 125 }`. |
| Superar la prueba de pedido no pagado | 1/1 | La propuesta literal resuelve `{ ok: false, total: 0 }`. |

[Rúbrica aprobada](../../preparacion-JS-003/plan-evaluacion.md) · [Respuesta original](respuesta.md) · [Propuesta literal](propuesta-qwen.js)

## Hallazgos técnicos

- Ambos `await` están en el lugar correcto. Se conserva la firma asíncrona, la URL, la rama para `PAGADO` y el resultado para los demás estados.
- En el original, `respuesta` es la promesa de `fetch`. El `TypeError` ocurre al intentar llamar a `respuesta.json()`, que no es una función en esa promesa. La explicación atribuye el fallo a `respuesta.estado`, una expresión ausente del original. Con solo el primer `await`, `datos` sigue siendo una promesa y la comparación con `PAGADO` resulta falsa.
- Leer una propiedad ausente de un objeto produce `undefined`. Leer una propiedad de `null` o `undefined` lanza `TypeError`. La predicción TC_05 confunde ambos casos.
- El `catch` vuelve a lanzar el mismo error. Los dobles confirmaron que se conserva la identidad de los errores de red y parseo. Su inclusión contradice la nota sobre la separación de robustez y deja intacto el comportamiento nominal.
- El ejemplo conceptual de Jest registra un mock de módulo `fetch`. La función usa el `fetch` global y el ejemplo no enlaza ese global con `mockFetch`. Se evaluó la propuesta con el doble del arnés local.

## Pruebas independientes

La propuesta se extrajo byte a byte del primer bloque JavaScript bajo «Bloque de Corrección Mínima» en `respuesta.md`. La extracción conserva los comentarios, el `try/catch`, espacios y terminadores. SHA-256 `d78e62f942b83afe867b2eda40b4af80a691db99eaf53655ad2c561eca7e326a`.

El arnés adaptado reutiliza los escenarios, el doble y las aserciones de `JS-003.test.cjs` (SHA-256 `4c600b4d402755238163ffc46016d1fc974a352a384d85d2fe44a0d19b9dd44e`). La versión de referencia obtuvo 18 aprobadas, 0 fallidas y 3 TODO. La propuesta obtuvo 2 de 2 pruebas puntuables y 8 de 8 comprobaciones complementarias. Estas últimas caracterizan el comportamiento bajo los datos simulados.

| Alcance | Escenario | Predicción de Qwen | Resultado observado | Llamadas |
|---|---|---|---|---|
| Puntuable | Pagado | TC_01, éxito con el monto | `{ ok: true, total: 125 }` con el monto del doble | `fetch → json` |
| Puntuable | No pagado | TC_02, `{ ok: false, total: 0 }` | Coincide con el resultado en el estado sintético `NO_PAGADO` | `fetch → json` |
| Complementaria | Error de red | TC_03, rechazo | Rechazo con el mismo `TypeError` del doble de red | Solo `fetch` |
| Complementaria | JSON inválido | TC_04, rechazo de parseo | Rechazo con el mismo `SyntaxError` del doble de JSON | `fetch → json` |
| Complementaria | JSON `{}` | TC_05, rechazo con `TypeError` | Resuelve `{ ok: false, total: 0 }` | `fetch → json` |
| Complementaria | JSON `null` | Sin predicción explícita | Rechazo con `TypeError` en la lectura de `datos.estado` | `fetch → json` |
| Complementaria | HTTP 404 con cuerpo pagado | Sin predicción explícita | `{ ok: true, total: 125 }` | `fetch → json` |
| Complementaria | HTTP 500 con cuerpo pagado | Sin predicción explícita | `{ ok: true, total: 125 }` | `fetch → json` |
| Complementaria | Pagado sin monto | Sin caso propuesto | `{ ok: true, total: undefined }` | `fetch → json` |
| Complementaria | Identificador `null` | Sin predicción explícita | URL terminada en `/null` y resultado pagado | `fetch → json` |

Cada operación de la traza ocurrió una sola vez. TC_01 a TC_05 son predicciones de Qwen. Los resultados de la tabla proceden del evaluador. Node.js v26.13.1 y los dos arneses devolvieron código 0, con stderr vacío. [Comandos](evidencias-ejecucion/comandos.json) · [Salida de referencia](evidencias-ejecucion/referencia.stdout.txt) · [Salida de la propuesta](evidencias-ejecucion/propuesta.stdout.txt)

## Captura y métricas

Captura completada el 27 de noviembre de 2026 con HTTP 200, `done=true` y `done_reason=stop`. Preparación a las 08:59:53,6585721, inicio a las 11:53:02,7246287 y fin a las 11:57:09,8576452, hora de Bogotá. Ollama fechó la respuesta a las 11:57:09,7154788.

| Métrica | Valor |
|---|---:|
| Duración total de Ollama | 246,666715100 s |
| Tiempo transcurrido según el registro de ejecución | 247,1330165 s |
| Tiempo de carga | 8,466032000 s |
| Tokens de entrada | 254 |
| Tiempo de procesamiento de entrada | 6,185535000 s |
| Velocidad de procesamiento de entrada | 41,06 tokens/s |
| Tokens de salida | 1594 |
| Tiempo de generación | 231,993343000 s |
| Velocidad de generación | 6,87 tokens/s |

Las velocidades se calcularon dividiendo cada recuento por la duración de su fase y convirtiendo nanosegundos a segundos. [Registro de ejecución](ejecucion.json) · [Respuesta JSON](respuesta.json)

Se verificaron 101 entradas SHA-256 en 13 manifiestos existentes, con cero discrepancias. El código archivado coincide byte a byte con el original (279 bytes, 8 CRLF). El prompt y la respuesta Markdown coinciden exactamente con sus campos JSON. Modelo `qwen3.5:4b`, Ollama cliente y servidor `0.40.18`, cuantización `Q4_K_M`, digest `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`. Configuración archivada con `stream=false`, `think=false`, `seed=27`, `temperature=0`, `top_k=20`, `top_p=0.95`, `num_ctx=8192` y `num_predict=3072`. [Manifiesto de captura](manifiesto-sha256.txt) · [Solicitud](solicitud.json) · [Entorno](entorno.json) · [Modelo](modelo.json)

