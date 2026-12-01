# JAVA-001-QW-NEW-02-01 — Detección de errores (Issue #27)

## Integridad y configuración

Las ocho entradas del [manifiesto de captura](manifiesto-sha256.txt) coinciden byte a byte con sus SHA-256. [Registro de cotejos](evidencias-compilacion/integridad.json). `prompt.txt` coincide exactamente con `solicitud.json.prompt` y `respuesta.md` con `respuesta.json.response`. El bloque Java del prompt coincide con `codigo-original.java` más un `CRLF` antes del cierre de la cerca. La plantilla `QW-NEW-02` coincide tras sustituir el marcador y normalizar los terminadores para ese cotejo.

La [fuente archivada](codigo-original.java) tiene SHA-256 `0e53943d009385b69d427fe609cf54d00de888a3fd335c05eb2fbe7e4219549c`. La fuente actual en `03-codigo-pruebas/Java/JavaHoraActual.java` **no** coincide: su línea 7 contiene `" 2026-11-24 "` en vez de `" 2026-11-20 "` (SHA-256 `55d2783bd631763ea7f0e6f9eee6c61359944826d026256361c605129a085fff`). El referente de la evaluación es la captura, no el árbol actual. Ninguna de las fuentes se modificó.

Modelo `qwen3.5:4b` (GGUF, `qwen35`, 4.2B, `Q4_K_M`, runner `llamacpp`), digest de la instalación reportada: `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`. Ollama cliente y servidor `0.40.18`. Solicitud archivada: `think=false`, `stream=false`, `temperature=0`, `seed=27`, `top_k=20`, `top_p=0.95`, `num_ctx=8192`, `num_predict=3072`; no se infieren opciones no enviadas. El estado «preparada; no ejecutada» de `entorno.json` es el de preparación; `ejecucion.json` y `respuesta.json` acreditan la finalización. No se consultó el motor nuevamente.

## Rendimiento archivado

| Campo | Bruto | Segundos o tasa |
|---|---:|---:|
| `total_duration` | 193560391100 ns | 193,560391100 s |
| `load_duration` | 10711402300 ns | 10,711402300 s |
| `prompt_eval_count` | 338 tokens | — |
| `prompt_eval_duration` | 15634310000 ns | 15,634310000 s |
| `eval_count` | 1007 tokens | — |
| `eval_duration` | 167189857000 ns | 167,189857000 s |
| Entrada | 338 / 15,634310000 | 21,6191 tokens/s |
| Salida | 1007 / 167,189857000 | 6,0231 tokens/s |

HTTP `200`, `done=true`, `done_reason=stop`. Tasas calculadas sobre sus respectivas fases, no sobre el tiempo total.

## Diagnóstico de la respuesta

Las citas proceden de la [respuesta final](respuesta.md). La clasificación evalúa lo dicho por Qwen, no si el evaluador pudo confirmar que ese error de diagnóstico ocurrió.

| Hallazgo | Clasificación | Evidencia y contraste |
|---|---|---|
| Tipo del receptor | Incorrecto | «Se llama a `fechaActual.format(...)`. El objeto `LocalDate` no tiene un método `format`»; `fechaActual` es `String`, no `LocalDate`. |
| Compilación original | Incorrecto | «`fechaActual.format(...)` fallará porque `LocalDate` no tiene esa firma de método.» `javac` devolvió 0. |
| API `LocalDate.format` | Incorrecto | «El objeto `LocalDate` no tiene un método `format` que acepte una cadena o formateador como argumento»; sí existe `format(DateTimeFormatter)`. La propuesta usa correctamente la alternativa `formatter.format(fechaObjeto)`. |
| `String.format` | Parcialmente correcto | «Uso incorrecto del método `format`» apunta a la línea defectuosa y reconoce que `String.valueOf(formatter)` devuelve `String`, pero «donde se espera un `DateTimeFormatter`» no describe la llamada real. Se resuelve a `String.format(String, Object...)`; con cero argumentos imprime la descripción del formateador, no una fecha. El patrón `dd-MM-yyyy` es válido. |
| Advertencia frente a error | Incorrecto | «Errores de Sintaxis / Compilación» clasifica como error lo que es legal y produce la advertencia `[static]` con `-Xlint:all`. El incumplimiento de salida es un defecto funcional separado. |
| Reloj frente a entrada | Correcto | «El objetivo es convertir la cadena de entrada, no la hora actual del sistema.» El original obtiene hoy pero descarta `fechaParaConvertir`; no es que la salida real ya use la fecha del reloj. |
| Espacios y parseo | Parcialmente correcto | «Aunque `LocalDate.parse` suele ser tolerante» y «si es estándar en versiones recientes» no describen el parseo ISO por defecto. El control sin `trim()` produjo `DateTimeParseException` en el índice 0. La recomendación de limpiar y el `trim()` del bloque sí resuelven el caso. El original nunca intenta parsear. |
| Variable sin uso | Incorrecto | «`fechaActual` se imprime como string pero nunca se usa para generar la salida final» no identifica la variable realmente sin uso: `fechaParaConvertir`. `fechaActual` se lee al imprimir y aparece como calificador en la llamada estática, aunque su contenido no determina la fecha de salida. |
| Import `LocalTime` | Omitido | No se diagnostica en la tabla. El bloque lo elimina, pero `javac -Xlint:all` no lo señaló como advertencia. |
| Segunda fecha ISO | Omitido | «Si se prueba con `"2026-11-20"`» repite la fecha original y además omite los espacios. La segunda fecha se probó por iniciativa del evaluador, no del modelo. |

### Falsos positivos (sin penalización adicional)

- **FP1 — fallo de compilación / método inexistente:** «`fechaActual.format(...)` fallará». La llamada estática es válida y solo genera `[static]`.
- **FP2 — tipo incompatible:** «El segundo argumento de la llamada a `format` es `String.valueOf(formatter)`». Es el único argumento explícito y su tipo es válido para `String.format`.
- **FP3 — API supuestamente inexistente:** «El objeto `LocalDate` no tiene un método `format` que acepte una cadena o formateador como argumento». Sí acepta `DateTimeFormatter`.
- **FP4 — variable sin uso:** «Variable no utilizada» atribuido a `fechaActual`, que se lee al imprimir. La variable sin uso es otra.

La tolerancia automática de espacios es una afirmación incorrecta de API, no otro defecto inexistente imputado al original. La omisión de la advertencia real tampoco se cuenta como falso positivo adicional.

## Compilación y ejecución

OpenJDK Temurin `25.0.5.1+2` LTS y `javac 25.0.5.1` (ambos comandos de versión: código `0`). [Comandos exactos, rutas temporales, argumentos, códigos y fuentes por SHA-256](evidencias-compilacion/comandos.json). Se compiló cada fuente como `JavaHoraActual.java` con `javac -encoding UTF-8 -Xlint:all -d`, en directorios de clases separados. No se modificó la propuesta archivada; para la prueba 2 se cambió solo el literal `" 2026-11-20 "` por `" 2031-03-05 "` en una copia temporal.

| Caso | `javac` | `java` | Resultado |
|---|---|---|---|
| Original archivado | `0`, [una advertencia `[static]` en línea 11](evidencias-compilacion/original-javac.stderr.txt) | `0`, sin stderr | [Salida](evidencias-compilacion/original-java.stdout.txt): imprime la entrada y `fecha formateadaValue(DayOfMonth,2)'-'Value(MonthOfYear,2)'-'Value(YearOfEra,4,19,EXCEEDS_PAD)`. **Defecto funcional**, no error de compilación. |
| Propuesta literal, fecha original | `0`, sin advertencias | `0`, sin stderr | [`Fecha formateada: 20-11-2026`](evidencias-compilacion/propuesta-1-java.stdout.txt), coincide exactamente salvo el terminador de plataforma. |
| Copia con fecha alternativa | `0`, sin advertencias | `0`, sin stderr | [`Fecha formateada: 05-03-2031`](evidencias-compilacion/propuesta-2-java.stdout.txt), coincide exactamente salvo el terminador de plataforma. |

El [control independiente de parseo](evidencias-compilacion/control-parse.stderr.txt) salió con `1`, como se esperaba para la entrada sin recortar. No es una prueba fallida de la propuesta.

## Calificación

**3/5 (60 %): detección 1/3 + corrección funcional 2/2.** Se aplican exclusivamente los dos criterios y rangos preestablecidos en el encargo; no se localizaron descriptores más finos por nivel en los documentos inspeccionados. El diagnóstico recibe 1/3: reconoce que la fecha debe derivarse de la cadena e identifica la necesidad de recortar y convertir la entrada, pero no explica la causa central (`String.format` estático), no distingue la advertencia del defecto y omite los elementos sin uso reales. La propuesta recibe 2/2 porque compila y produce exactamente ambas salidas a partir de los literales con espacios, no del reloj. Falsos positivos registrados apar
