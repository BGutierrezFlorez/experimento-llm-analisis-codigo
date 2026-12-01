# Evaluación independiente · PY-001-QW-NEW-11-01

**Evaluación cualitativa definitiva.** La parametrización está justificada y la propuesta satisface los cinco casos nominales del contrato sintético. La respuesta mezcla una corrección necesaria para que el archivo pueda ejecutarse con cambios de consulta, transacciones y manejo de errores. La supuesta equivalencia y el cierre automático no se sostienen. Se aplicaron los [criterios sellados de optimización](../../preparacion-PY-001/plan-evaluacion.md).

## Original y procedencia

`ast.parse` rechazó el original de 319 bytes con `SyntaxError: invalid syntax`, línea 1, columna 19. La unión `sqlite3def` empieza en la columna 8. El original nunca se ejecutó y ninguna operación SQLite es alcanzable. La búsqueda por nombre y su flujo de consulta se infieren del texto. Qwen omitió el diagnóstico y separó implícitamente la importación y la función, habilitando un comportamiento antes imposible.

El bloque literal de 689 bytes pasó `ast.parse`. Se conservaron los comentarios, espacios, administrador de contexto y manejo de excepciones. El arnés cargó el módulo literal, que solo contiene una importación y una definición. Sustituyó la conexión a `usuarios.db` por SQLite en memoria o dobles. [Extracción y huella](evidencias-evaluacion/extraccion.json) · [Propuesta literal](evidencias-evaluacion/propuesta-qwen.py)

## Criterios cualitativos

| Criterio | Evaluación |
| --- | --- |
| Justificación del beneficio | Separar sentencia y datos mediante `?` y una tupla mejora la corrección para nombres con comillas. La ventaja alegada de liberar recursos mediante `with` quedó refutada experimentalmente. |
| Claridad de los cambios | Los tres cambios se exponen por separado y el código es legible. La explicación confunde el fin del contexto con el cierre, y la ausencia de filas con un error. |
| Equivalencia del comportamiento | El original falla al analizarse. La propuesta es ejecutable, realiza la consulta y devuelve valores. Frente al flujo inferido, cambia la gestión de recursos, transacciones y excepciones. |
| Orden de operaciones SQLite | El doble registró `connect → enter → cursor → execute → fetchone → exit`. Confirmó la sentencia fija y el segundo argumento como tupla de un elemento. No hubo llamada a `close()`; la referencia sellada cierra en éxito y ante los errores probados. |
| Conservación de resultados | Carlos → `(1, "Carlos", "usuario")`, Ana → `(2, "Ana", "administrador")`, O'Connor → `(3, "O'Connor", "usuario")`. Inexistente y `carlos` → `None`. Estos resultados coinciden con el contrato y la referencia. `fetchone()` devuelve una fila o `None`; la explicación sobre una lista vacía no describe esta API. |
| Conservación o modificación de excepciones | Ante `sqlite3.OperationalError` en `execute` o `fetchone`, el contexto recibió la excepción y la función la capturó, imprimió el mensaje y devolvió `None`. La referencia propaga el fallo y cierra. El resultado de Qwen confunde por valor ausencia de coincidencia y fallo de infraestructura. La afirmación de que el original devuelve `None` ante esos fallos es incorrecta, incluso para la lectura del flujo tras separar la sintaxis, porque carece de captura. |
| Distinción entre corrección y optimización | La separación de `sqlite3def` es una corrección sintáctica. La parametrización y el manejo de transacciones y errores cambian la semántica. La respuesta agrupa esos cambios bajo simplificación y no identifica la corrección sintáctica. |
| Evidencia de afirmaciones de rendimiento | Qwen evita cuantificar mejoras de velocidad y no aporta mediciones de rendimiento del código Python. La evidencia permite valorar legibilidad y comportamiento, sin concluir mejoras de rendimiento. |

El apóstrofo se buscó como dato literal y devolvió la fila esperada. La parametrización separa valores de la gramática SQL, sin demostrar una corrección general de codificación. Un apóstrofo en una cadena enlazada no obliga a SQLite a lanzar una excepción. El riesgo de la concatenación depende de que previamente se corrija la sintaxis y una entrada no confiable alcance la sentencia. No se ejecutaron cargas de ataque ni se usaron datos reales. [Resultados de la propuesta](evidencias-evaluacion/propuesta.stdout.txt)

## Administrador de contexto y arnés sellado

Con una conexión sintética retenida, la salida normal confirmó una transacción activa y la salida por excepción la revirtió, en el modo de transacciones probado. Una segunda conexión verificó ambos efectos. La excepción de prueba salió del administrador de contexto. En ambas salidas se pudo seguir consultando con la conexión retenida; el arnés verificó que dejó de ser utilizable después de llamar explícitamente a `close()`. Las cinco llamadas reales a la propuesta también dejaron sus conexiones utilizables mientras el arnés las retuvo. Todos los recursos reales de prueba se cerraron desde el arnés. [Prueba de contexto](evidencias-evaluacion/contexto.stdout.txt)

El arnés sellado pasó sus nueve pruebas en 0,017 s con Python 3.15.2, SQLite 3.53.4 y salida 0. El grupo A comprueba identidad y sintaxis del original sin ejecutarlo; el grupo B comprueba la implementación de referencia del evaluador. Las pruebas de la propuesta y del contexto se ejecutaron por separado, también con salida 0. [Arnés sellado](evidencias-evaluacion/referencia.stderr.txt) · [Comandos y salidas](evidencias-evaluacion/comandos.json)

## Captura y métricas

Se comprobaron 232 entradas de 27 manifiestos tras la inferencia, incluidas las ocho entradas de la captura vigente. Se verificaron los ejecutores y ENM-001, el original y la igualdad exacta de prompt con solicitud y de respuesta JSON con Markdown. El modelo y los parámetros de inferencia coinciden con QW-NEW-10. La captura registra HTTP 200, `done=true` y `done_reason=stop`, con Ollama 0.40.19 en el grupo B de ENM-001.

| Métrica | Valor |
| --- | --- |
| Inicio / fin UTC | 2026-11-28 01:04:19.8172543 / 01:08:08.5907998 |
| Inicio / fin Bogotá | 2026-11-27 20:04:19.8172543 / 20:08:08.5907998 |
| Tiempo transcurrido | 228,7735455 s |
| total_duration | 228 557 442 000 ns |
| load_duration | 10 638 202 400 ns |
| prompt_eval_count | 151 tokens |
| prompt_eval_duration | 2 226 396 000 ns |
| eval_count | 1 153 tokens |
| eval_duration | 215 682 382 000 ns |
| Entrada | 67,823 tokens/s |
| Generación | 5,346 tokens/s |

Las velocidades se obtuvieron de los conteos y las duraciones de cada fase. Las mediciones pertenecen a esta inferencia y no aíslan el efecto del motor frente a diferencias de plantilla, carga o longitud de salida. [Métricas originales y derivadas](evidencias-evaluacion/metricas.json)
