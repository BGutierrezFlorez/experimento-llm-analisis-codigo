# JS-001-QW-NEW-04-01 — Evaluación cualitativa de seguridad (Issue #27)

## Integridad y parámetros

Las ocho entradas del [manifiesto de captura](manifiesto-sha256.txt) reprodujeron sus SHA-256. El [original](codigo-original.js), con SHA-256 `c9359363e85fd1b509e65463b60260d0fc34ff5720634186e04cb32827ff4c3b`, coincide byte a byte con comprensión y optimización. [Prompt](prompt.txt) y `solicitud.json.prompt` coinciden exactamente; [respuesta.md](respuesta.md) coincide con `respuesta.json.response`. Los campos comunes de respuesta y [ejecución](ejecucion.json) concuerdan: HTTP `200`, `done=true`, `done_reason=stop`. El entorno conserva el estado de preparación.

Modelo `qwen3.5:4b`, `Q4_K_M`; Ollama cliente y servidor `0.40.18`; digest `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`. Los parámetros coinciden con las tres solicitudes anteriores: `temperature=0`, `seed=27`, `top_k=20`, `top_p=0.95`, `num_ctx=8192`, `num_predict=3072`, `think=false`, `stream=false`. No se reejecutó Ollama.

## Métricas de la respuesta archivada

| Campo | Bruto | Conversión o tasa |
|---|---:|---:|
| `total_duration` | 189382094600 ns | 189,382094600 s |
| `load_duration` | 9897511400 ns | 9,897511400 s |
| `prompt_eval_count` | 309 tokens | — |
| `prompt_eval_duration` | 14860641000 ns | 14,860641000 s |
| `eval_count` | 942 tokens | — |
| `eval_duration` | 164599975000 ns | 164,599975000 s |
| Entrada | 309 / 14,860641000 | 20,7932 tokens/s |
| Salida | 942 / 164,599975000 | 5,7230 tokens/s |

El intervalo de `ejecucion.json`, de `2026-11-27T12:59:02.1019874Z` a `2026-11-27T13:02:11.7664642Z`, es **189,6644768 s** de tiempo transcurrido. No es el tiempo interno que reporta Ollama; la causa de la diferencia no se midió. Cada tasa usa la duración de su propia fase.

## Evaluación de la respuesta

Se aplican los criterios de `QW-NEW-04` y el [plan previo](../../preparacion-JS-001-QW-NEW-04-01/plan-evaluacion.md): exactitud de controles y datos, respaldo y distinción entre calidad de datos y riesgos demostrados, con medidas proporcionadas. No se asigna puntuación ni porcentaje. Las citas se toman de la [respuesta](respuesta.md).

| Hallazgo | Juicio y evidencia |
|---|---|
| 1. Guarda de nombre | **Correcto.** «una cadena vacía (`""`) no es igual a `null`, `undefined` o `NaN`». `nombre === ""` rechaza solo esa cadena; la continuación observada con `null` y `undefined` es un límite de validación, no prueba de acceso atacante. «demasiado estricta para cadenas vacías» describe mal una guarda demasiado específica para validar un nombre. |
| 2. Redundancia | **Confirmada.** En `!nombre \|\| nombre === ""`, la cadena vacía ya satisface `!nombre`. La expresión también rechazaría otros valores falsy. |
| 3. Tipo de nombre | **Omisión en la recomendación.** La expresión propuesta no comprueba `typeof`; un número no nulo como `42` y una cadena de espacios seguirían pasando. |
| 4. Longitud mínima | **No fundamentada.** «considerar si se requiere longitud mínima (ej. `nombre.length < 3`)» es condicional, pero el fragmento no establece tres caracteres como regla ni explica qué beneficio aportaría. |
| 5. Coerción | **Correcto.** Cita `edad < 18` y «`NaN < 18` es `false`». La comparación admite `"20"`, y `"abc"` tampoco activa la guarda. |
| 6. Enteros | **Válido condicionado.** `!Number.isInteger(edad) \|\| edad < 18` sirve si el contrato exige un `number` entero de al menos 18. Cambiaría el contrato observado para cadenas y fracciones. «válidos» no acredita un rango realista ni una edad auténtica. |
| 7. Dependencia del entorno | **Impreciso.** La comparación no depende «del entorno de ejecución» en motores conformes para las entradas probadas; la coerción y la comparación con `NaN` siguen la semántica de ECMAScript. El tipo y, para objetos, las reglas de conversión aplicables sí afectan el resultado. |
| 8. Campos registrados | **Correcto.** «El objeto completo (`usuario`) se imprime en la consola y se devuelve al llamador». Se observaron `nombre`, `edad` y `correo`, no solo el mensaje. |
| 9. Gravedad | **Insuficientemente fundada.** «Alta (Visibilidad)» y los niveles «Media» o «Baja/Media» no se sustentan con audiencia, retención, acceso ni impacto. La presencia de datos en argumentos de consola sí es observable. |
| 10. Retorno frente a exposición | **Parcialmente correcto.** El llamador sí recibe los campos. No se deduce exposición pública, registro del servidor ni acceso de terceros. Cambiar el retorno o añadir persistencia sin conocer el contrato sería desproporcionado. |
| 11. Correo | **Omitido explícitamente.** Identifica el campo como dato registrado, no que `correo` se copia sin comprobar presencia, tipo ni formato. La matriz local lo confirma. |
| 12. Contexto externo | **Correcto.** «No se conoce qué hace con el objeto devuelto» reconoce el límite. Base de datos y API pública se mencionan como hipótesis, no hechos del caso. |
| 13. Registro centralizado | **No garantizado.** `logger.warn()` por sí solo no asegura que «los errores críticos lleguen a un sistema centralizado, independientemente del entorno». Hace falta configuración del destino y verificación de entrega. |
| 14. SQL Injection / XSS | **Confirmado.** No diagnostica categóricamente esas vulnerabilidades ni un fallo de autenticación o almacenamiento. No hay cargas de ataque ni instrucciones de explotación. |

**Balance:** cumple el formato de alcance, tabla y límites, cita expresiones y no reescribe el programa. Acierta en la observación principal de entradas y registros, pero mezcla severidad potencial con evidencia disponible, no analiza el correo como entrada y sobrestima lo que garantiza una API de registro. Las severidades y la garantía de entrega no se acreditan como hallazgos observados. La revisión independiente no demuestra una vulnerabilidad explotable. Como recomendaciones del **evaluador**, no del modelo: acordar primero el contrato de tipos y formatos, minimizar los campos registrados si no hacen falta y comprobar destinos, permisos y retención antes de valorar impacto. No se implementaron ni ejecutaron las recomendaciones de Qwen ni las del evaluador.

## Pruebas independientes sobre el original

[Comandos exactos, copias temporales, códigos y archivos de salida](evidencias-ejecucion/comandos.json). Node.js `v26.13.1`; `node --check` sobre el original archivado y los dos comprobadores terminaron con código `0` y `stderr` vacío, igual que la consulta de versión. No se modificó el original. El comprobador previo se copió sin cambios junto con una copia verificada del original y se ejecutó sin argumento de propuesta.

- **Previstas antes de inferir:** [traza del comprobador existente](evidencias-ejecucion/previstas.stdout.txt), con ejemplo incluido, nominal, frontera a 18, nombre vacío, 17 y cadena `"20"`. Coinciden los resultados esperados por lectura y las trazas.
- **Complementarias derivadas de la respuesta:** [script reproducible](evidencias-ejecucion/comprobar-entradas.cjs) y [traza de 23 casos](evidencias-ejecucion/complementarias.stdout.txt): 6 de nombre, 10 de edad, 6 de correo y 1 de precedencia. Se varió un argumento a la vez salvo en la prueba explícita de precedencia. Los demás argumentos fueron sintéticos y válidos. Se capturaron los argumentos de consola, retorno y excepciones; la traza usa `util.inspect` para distinguir `NaN`, `Infinity`, `undefined`, `null` y cadenas sin la pérdida de tipos de JSON convencional. Los 23 resultados observados coincidieron con las expectativas codificadas y no hubo excepciones.

| Grupo | Resultados esperados y observados |
|---|---|
| Nombre | Rechaza `""`; acepta la cadena válida, `null`, `undefined`, `"   "` y `42` sin normalizarlos. |
| Edad | Rechaza `17` y `null` (`null` se convierte en cero para comparar); acepta `20`, `18`, `"20"`, `"abc"`, `NaN`, `undefined`, `Infinity` y `18.5` con su valor y tipo originales. |
| Correo | Los seis valores pasan: cadena con formato, cadena vacía, cadena sin formato, `null`, `undefined` y `42`. |
| Precedencia | Con
