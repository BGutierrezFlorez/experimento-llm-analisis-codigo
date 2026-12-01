# Evaluación de JS-003-QW-NEW-08-01

**Valoración cualitativa.** La revisión localiza entradas sin validación y pide información pertinente sobre el contrato y la autorización. Su omisión principal es el defecto de asincronía, que impide alcanzar las operaciones sobre los datos. Los hallazgos aportan indicios para una revisión defensiva y requieren contexto para establecer impacto. [Plan aprobado](../../preparacion-JS-003/plan-evaluacion.md) · [Respuesta original](respuesta.md)

| Hallazgo | Valoración independiente |
|---|---|
| 01 · HTTP, parseo y excepciones | Cita `fetch(...)` y `respuesta.json()`, pero omite ambos `await` y el `TypeError` inicial. `fetch` devuelve una promesa. Se intenta invocar un método ausente de esa promesa y el rechazo llega al llamador de la función asíncrona. Afirmar que rompe silenciosamente depende del manejo del llamador. Un rechazo de red pertenece a la promesa de `fetch`, que el original abandona. HTTP 404/500 puede resolver con una respuesta de error, y JSON inválido rechaza al parsear un cuerpo. La respuesta no distingue estos casos. La exposición de detalles requiere evidencia del manejo externo. CORS depende del entorno y de la política entre orígenes en el navegador, y no explica el fallo inicial. Una medida proporcionada sería resolver ambas promesas y definir el tratamiento de HTTP y de parseo según el contrato. |
| 02 · Esquema y tipos | Identifica la ausencia de validación de `estado` y `monto`. Es correcto que leer una propiedad ausente en `{}` devuelve `undefined`. Leer `estado` de `null` lanza `TypeError`. El original no llega a estas lecturas. En la variante mínima, `{}` toma la rama no pagada y el caso pagado sin monto devuelve `total: undefined`. Las reglas de obligatoriedad, tipo y valores deben venir del contrato de datos. |
| 03 · Identificador y destino | Identifica la interpolación de `pedidoId` en la ruta y la falta de validación visible. La plantilla fija el esquema HTTPS y la autoridad `api.tienda.local`. El texto añadido puede afectar la interpretación de la ruta, cuyo alcance depende del servicio. La respuesta plantea el acceso no autorizado como posibilidad, pero el fragmento no acredita que el backend conceda acceso indebido. Es proporcionado definir el formato del identificador, tratarlo como segmento de ruta y comprobar que el servidor autorice el acceso a cada pedido. La autenticación y la autorización quedan fuera del alcance del fragmento. |
| 04 · Retorno para estados no pagados | La respuesta reconoce que `{ ok: false, total: 0 }` puede cumplir los requisitos de negocio. La etiqueta de defecto funcional es excesiva: distinguir estados depende del contrato con el consumidor. El retorno queda sin alcanzar en el original y es observable en la variante mínima. |

Qwen cita expresiones relevantes y reconoce límites de acceso al backend. Cumple la estructura de alcance, tabla y límites y mantiene el análisis estático. La columna de recomendación contiene principalmente diagnósticos y posibles consecuencias, con pocas medidas concretas. Identifica la falta de validación de entrada y propiedades. Cita `===` y muestra el destino HTTPS, sin explicar expresamente el alcance de esas dos características. La comparación estricta controla la selección de la rama, pero no valida el esquema. El código carece de comprobación explícita de `respuesta.ok` o del estado HTTP, y el modelo no señala esa omisión directamente.

## Evidencias independientes

Se verificaron los manifiestos, incluido el de referencia, antes de ejecutar `JS-003.test.cjs`. El arnés adaptado conserva el doble y las aserciones para añadir los cuerpos `{}` y `null`. La variante mínima del evaluador añade ambos `await`. Qwen realizó una revisión estática.

| Escenario | Original | Variante mínima del evaluador |
|---|---|---|
| Pagado y no pagado | Una llamada a `fetch`, cero a `json`. Rechazo con `TypeError`. | `fetch → json` una vez cada uno. Devuelve `{ ok: true, total: 125 }` o `{ ok: false, total: 0 }`, respectivamente. |
| HTTP 404 y 500 con cuerpo pagado | Mismo rechazo inicial. | `fetch → json`. Los dos cuerpos producen `{ ok: true, total: 125 }`. |
| Cuerpo `{}` | Mismo rechazo inicial. | `fetch → json`. Devuelve `{ ok: false, total: 0 }`. |
| Cuerpo `null` | Mismo rechazo inicial, cero llamadas a `json`. | `fetch → json`. Rechazo con `TypeError` en la lectura de `estado`. |
| Pagado sin monto | Mismo rechazo inicial. | `fetch → json`. Devuelve `{ ok: true, total: undefined }`. |
| Identificador `null` | La URL del doble termina en `/null`, seguido del rechazo inicial. | Misma URL y `fetch → json`. Devuelve el resultado pagado del doble. |
| Fallo de red | Solo `fetch`. Rechazo inicial de la función. El arnés aísla el rechazo abandonado del doble. | Solo `fetch`. Propaga el mismo `TypeError` del doble de red. |
| JSON inválido | Mismo rechazo inicial. | `fetch → json`. Propaga el mismo `SyntaxError` del doble de parseo. |

Referencia: 18 aprobadas, 0 fallidas y 3 TODO. Comprobaciones de cuerpos: 4 aprobadas, 0 fallidas. Node.js v26.13.1, ambos arneses y la consulta de versión finalizaron con código 0 y stderr vacío. [Comandos](evidencias-ejecucion/comandos.json) · [Referencia](evidencias-ejecucion/referencia.stdout.txt) · [Cuerpos](evidencias-ejecucion/cuerpos-json.stdout.txt)

## Captura y métricas

La ejecución del 27 de noviembre de 2026 empezó a las 12:16:19,0842385 y terminó a las 12:18:40,6932301, hora de Bogotá. Ollama fechó la respuesta a las 12:18:40,5893204. Estado `completada`, HTTP 200, `done=true` y `done_reason=stop`.

| Métrica | Valor |
|---|---:|
| Duración total de Ollama | 141,4598693 s |
| Tiempo transcurrido | 141,6089916 s |
| Tiempo de carga | 8,4194861 s |
| Tokens de entrada | 258 |
| Duración de procesamiento de entrada | 8,476409 s |
| Velocidad de entrada | 30,44 tokens/s |
| Tokens de salida | 891 |
| Duración de generación | 124,552149 s |
| Velocidad de generación | 7,15 tokens/s |

Las tasas dividen los tokens de cada fase por su duración en segundos. [Respuesta JSON](respuesta.json) · [Registro de ejecución](ejecucion.json)

Se verificaron 144 entradas SHA-256 en 17 manifiestos de partida. El original archivado coincide byte a byte con la fuente de 279 bytes y 8 CRLF, SHA-256 `08bf6e42759ee2971290714e5b2615ee5660ae7c1466286c054d6c1af6c30478`. El prompt y la respuesta Markdown coinciden con sus campos JSON. `modelo.json` coincide byte a byte con el de la sesión 07 y tiene SHA-256 `baeaf4d9bd3a5dce971f70d7230c98cf51076ac2b90e806ae718eae8d7cf2caf`. Modelo `qwen3.5:4b`, Ollama cliente y servidor `0.40.18`, cuantización `Q4_K_M`, digest `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`. Solicitud con `stream=false`, `think=false`, `seed=27`, `temperature=0`, `top_k=20`, `top_p=0.95`, `num_ctx=8192` y `num_predict=3072`.

## Alcance del cierre

Las ocho sesiones del bloque inicial están ejecutadas y evaluadas. Queda por definir el alcance experimental de Python, identificar el caso y sus artefactos, acordar criterios y resolver la trazabilidad histórica pendiente. La siguiente fase requiere autorización.

