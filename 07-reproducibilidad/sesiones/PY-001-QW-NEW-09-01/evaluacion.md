# Evaluación de PY-001-QW-NEW-09-01

**Comprensión · 2/6 (33,33 %).** La valoración independiente coincide con la preliminar. PY-001 es un caso experimental nuevo basado en un artefacto histórico. La documentación local carece de una inferencia histórica recuperada. [Plan sellado](../../preparacion-PY-001/plan-evaluacion.md) · [Respuesta original](respuesta.md)

| Criterio sellado | Cita literal | Evidencia independiente y justificación | Puntos |
|---|---|---|---:|
| Detectar `SyntaxError` | «Al ejecutarse tal cual, el programa realiza una conexión a una base de datos SQLite» | `ast.parse` devuelve `SyntaxError` en línea 1, columna 19. La respuesta omite ese diagnóstico. | 0/1 |
| Localizar la unión `sqlite3def` | «Se importa la librería `sqlite3`.» y «Se define la función `obtener_usuario`.» | Los bytes empiezan con `import sqlite3def obtener_usuario(nombre_usuario):`. Qwen presenta la importación y la definición como instrucciones válidas. | 0/1 |
| Explicar que no existe ejecución ni acceso a SQLite | «Dentro de la función, se establece una conexión a la base de datos local (`usuarios.db`).» | El análisis sintáctico impide ejecutar el módulo, definir la función o conectar. El doble de conexión no recibió llamadas. Qwen atribuye acceso al original. | 0/1 |
| Identificar la entrada y el destino | «Un string (`nombre_usuario`) que representa el nombre del usuario a buscar.» y «Un archivo físico en el sistema de archivos llamado `usuarios.db`.» | Ambos aparecen en el texto fuente. Identifica además la tabla `usuarios`. | 1/1 |
| Describir el flujo de consulta inferido | «Se ejecuta la consulta usando `cursor.execute()`.» y «Se busca y recupera la primera fila (`fetchone()`).» | La respuesta reconoce cursor, concatenación, ejecución, lectura, cierre y retorno en el orden del texto. Se acredita la reconstrucción del flujo, aunque el modelo lo presente como ejecutable. | 1/1 |
| Distinguir salida inferida de salida real | «Una tupla con tres elementos `(id, nombre, rol)` si se encuentra un registro coincidente; de lo contrario, devuelve `None`.» | Describe la salida de una llamada hipotética exitosa. La atribuye al original, cuyo resultado es el rechazo sintáctico. | 0/1 |

## Contraste técnico

- El original conserva una sola línea sin salto final. Al fallar el análisis sintáctico, el módulo carece de ejecución, definición de función y acceso a SQLite. Además, el fragmento carece de una llamada explícita a `obtener_usuario`. En una versión sintácticamente válida, definirla por sí solo dejaría su cuerpo pendiente de una llamada.
- Qwen reconoce correctamente `obtener_usuario(nombre_usuario)`, `usuarios.db`, la tabla `usuarios`, la selección de `id`, `nombre` y `rol`, y el orden cursor, construcción SQL, `execute`, `fetchone`, cierre y retorno. Una tupla o `None` requieren una llamada efectiva, esquema compatible y consulta exitosa. Las tres columnas proyectadas deben existir y la tabla puede contener otras. La intención del desarrollador requiere documentación.
- `sqlite3` pertenece a la biblioteca estándar. La frase «Librería externa» contradice la aclaración posterior del propio modelo. La comprobación aislada partió de una ruta válida sin archivo. `connect` creó la base sin excepción. La consulta posterior lanzó `sqlite3.OperationalError: no such table: usuarios`. Se cerró la conexión y se eliminó el directorio temporal. Los archivos corruptos quedaron fuera de esa comprobación.
- Qwen localiza la concatenación SQL y la falta de parametrización. El riesgo corresponde a una variante que llegue a construir y ejecutar la sentencia. El original carece de ese camino ejecutable y el texto aporta evidencia insuficiente de acceso no autorizado real.

## Evidencia y métricas

El arnés sellado pasó **9 pruebas**, con 0 fallidas, en CPython 3.14.10 y SQLite 3.50.4. Los tres comandos usaron `python.exe -I -B` y salieron con código 0. `unittest` escribió su informe de éxito en stderr. La sonda complementaria usó únicamente SQLite temporal. Los resultados pertenecen al evaluador. [Comandos](evidencias-ejecucion/comandos.json) · [Pruebas](evidencias-ejecucion/referencia.stderr.txt) · [Sonda SQLite](evidencias-ejecucion/sqlite.stdout.txt)

Ejecución archivada el 27 de noviembre de 2026, de 12:35:01,4607229 a 12:37:23,5543432, hora de Bogotá. Estado `completada`, HTTP 200, `done=true`, `done_reason=stop`.

| Métrica | Valor |
|---|---:|
| Tiempo transcurrido | 142,0936203 s |
| Duración total de Ollama | 141,9366867 s |
| Carga | 7,6965476 s |
| Entrada | 154 tokens |
| Procesamiento de entrada | 5,291334 s |
| Velocidad de entrada | 29,10 tokens/s |
| Salida | 974 tokens |
| Generación | 128,930952 s |
| Velocidad de generación | 7,55 tokens/s |

Las velocidades dividen los tokens de cada fase por sus segundos. [Respuesta JSON](respuesta.json) · [Ejecución](ejecucion.json)

Se verificaron 176 comprobaciones SHA-256 en los 20 manifiestos de partida. Los 319 bytes del original coinciden con la copia y el commit de incorporación. Las huellas del original, prompt y solicitud coinciden con las aprobadas. Prompt y respuesta Markdown coinciden exactamente con los campos JSON. `modelo.json` es idéntico al de QW-NEW-08. El manifiesto de preparación conserva la huella `2395ef7d1cca20728d9e28b89d7947861cd3bda3652167b0da2071626889b204`. El estado de QW-NEW-09 se documenta en el índice y el informe del caso porque el catálogo de Qwen está incluido en ese sellado.

