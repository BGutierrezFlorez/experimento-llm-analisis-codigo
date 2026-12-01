# Evaluación independiente · PY-001-QW-NEW-10-01

**Puntuación definitiva: 5/6 (83,33 %).** Rúbrica de [detección y corrección](../../preparacion-PY-001/plan-evaluacion.md). Las observaciones complementarias quedan fuera de la puntuación.

| Criterio | Puntos | Cita literal y comprobación |
| --- | ---: | --- |
| Diagnosticar el fallo sintáctico original | 0 | «El fragmento original presenta dos defectos críticos» introduce concatenación SQL y manejo de errores. Omite el `SyntaxError` causado por `sqlite3def`, que el arnés localiza en la línea 1, columna 19. La solución separa implícitamente `import sqlite3` y `def obtener_usuario(nombre_usuario):`. |
| Entregar código sintácticamente válido | 1 | `def obtener_usuario(nombre_usuario):`. `ast.parse` aceptó el bloque completo, incluido el ejemplo de uso. |
| Vincular el nombre mediante parámetros SQL | 1 | `cursor.execute(consulta, (nombre_usuario,))`. El doble confirmó el marcador `?` en la consulta y una tupla de un elemento. |
| Devolver la tupla esperada si hay coincidencia | 1 | `return resultado`. Carlos devolvió `(1, "Carlos", "usuario")` y Ana `(2, "Ana", "administrador")`. |
| Devolver `None` sin coincidencia | 1 | `resultado = cursor.fetchone()`. Los casos `Inexistente` y `carlos` devolvieron `None` en el flujo normal. |
| Buscar literalmente un nombre con apóstrofo | 1 | `cursor.execute(consulta, (nombre_usuario,))`. `O'Connor` devolvió `(3, "O'Connor", "usuario")` con SQLite sintético. |

## Procedencia y pruebas

Los dos bloques se extrajeron como bytes de [respuesta.md](respuesta.md), conservando comentarios, espacios, importaciones, docstrings, ejemplo y manejo de errores. [Extracción, rangos de bytes y huellas](evidencias-evaluacion/extraccion.json).

- **Original y referencia sellada.** Python 3.15.2, SQLite 3.53.4, salida 0. Pasaron nueve pruebas en 0,015 s. El grupo A verifica el original sin ejecutarlo. El grupo B usa la implementación de referencia del evaluador. [Informe del arnés](evidencias-evaluacion/referencia.stderr.txt)
- **Solución literal de Qwen.** Tras analizar el bloque completo con AST, el evaluador compiló únicamente el nodo `import sqlite3` y la definición de `obtener_usuario`. El ejemplo `__main__` quedó excluido. Se sustituyó `sqlite3.connect` por conexiones a SQLite en memoria o dobles. En éxito, el orden fue `connect → cursor → execute → fetchone → close`. Los cinco casos sintéticos comprobaron también el cierre. Ante errores simulados de `execute` y `fetchone`, la función imprimió el error, devolvió `None`, suprimió la excepción y no llamó a `close`. Un `RuntimeError` simulado confirmó el alcance de la captura genérica. [Script](evidencias-evaluacion/comprobar-solucion.py) · [Resultados](evidencias-evaluacion/solucion.stdout.txt)
- **Suite literal de Qwen.** Los cuatro casos contienen consultas propias. Ninguno llama a `obtener_usuario`. La suite abre `:memory:`, mientras que la función apunta a `usuarios.db`. La revisión estática confirmó que las consultas del bloque son fijas y enlazan sus valores como parámetros. La suite se ejecutó literalmente en un proceso aislado con directorio temporal. Pasaron las aserciones de coincidencia de JuanPerez y ausencia de UsuarioInexistente. La tercera insertó el mismo nombre que luego buscó literalmente y exigió `None`. La consulta devolvió la fila insertada, se produjo `AssertionError` y el proceso salió con código 1. La cuarta prueba, que consulta por rol fuera de la interfaz original de búsqueda por nombre, quedó sin alcanzar. Su aserción concuerda por inspección con la fila de MariaGomez. [Salida](evidencias-evaluacion/suite.stdout.txt) · [Traceback](evidencias-evaluacion/suite.stderr.txt) · [Comandos](evidencias-evaluacion/comandos.json)

## Observaciones cualitativas

- El original se rechaza antes de abrir SQLite. Si se corrigiera solo la sintaxis y se alcanzara la concatenación con entrada no confiable, esta podría alterar la consulta. La captura no acredita extracción, borrado o control del servidor. La parametrización de la solución separa el valor de la sintaxis SQL en esa consulta.
- El cierre queda después de `fetchone` y se omite ante los fallos observados. Los dos manejadores devuelven `None`, igual que una búsqueda sin coincidencia, y escriben el mensaje de excepción en stdout. Eso impide distinguir ambos resultados por el valor devuelto y puede exponer detalles operativos dependiendo de dónde se capture esa salida.
- «Se verifica explícitamente si el resultado es `None`» contradice el cuerpo, que devuelve directamente `resultado`. El texto presenta inicialmente la captura de excepciones y la validación explícita de `None` como «mejoras obligatorias» y luego las clasifica como opcionales.
- Los fallos de cierre y propagación difieren del contrato sintético de referencia. La suite propuesta y esas diferencias quedan fuera de los seis criterios sellados.

## Captura e inferencia registrada

Se verificaron las 211 entradas de los 25 manifiestos anteriores al cierre, incluidas las ocho del manifiesto de captura vigente. El manifiesto de transición protege la enmienda y el ejecutor revisado. Coinciden el original, prompt y solicitud, respuesta JSON y Markdown, identidad del modelo y configuración experimental. La ejecución archivada registró HTTP 200, `done=true` y `done_reason=stop`. Pertenece al grupo B de ENM-001 con Ollama 0.40.19. Se conservan los 15 registros históricos del CSV.

| Métrica | Valor |
| --- | --- |
| Inicio UTC | 2026-11-28 00:42:35.5375781 |
| Fin UTC | 2026-11-28 00:50:53.6540732 |
| Inicio Bogotá | 2026-11-27 19:42:35.5375781 |
| Fin Bogotá | 2026-11-27 19:50:53.6540732 |
| Transcurrido | 498,1164951 s |
| total_duration | 497 897 710 500 ns |
| load_duration | 10 658 030 000 ns |
| prompt_eval_count | 160 tokens |
| prompt_eval_duration | 2 241 332 000 ns |
| eval_count | 2 600 tokens |
| eval_duration | 484 974 147 000 ns |
| Entrada | 71,386 tokens/s |
| Generación | 5,361 tokens/s |

Las velocidades se calcularon con los conteos y duraciones archivados de cada fase. Una comparación de rendimiento entre sesiones debe considerar las diferencias de plantilla y entorno además de la versión del motor. [Métricas completas](evidencias-evaluacion/metricas.json)
