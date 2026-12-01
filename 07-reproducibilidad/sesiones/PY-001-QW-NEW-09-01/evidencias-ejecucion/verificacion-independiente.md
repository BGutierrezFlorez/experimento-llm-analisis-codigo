# Verificación independiente de cierre

La aplicación de los seis criterios sellados produce **2/6**. Se acreditan la entrada y el destino (`nombre_usuario`, `usuarios.db`, tabla `usuarios)) y la descripción del flujo inferido (cursor, construcción SQL, `execute`, `fetchone`, cierre y retorno). Los otros cuatro criterios pierden el punto porque la respuesta omite `SyntaxError`, omite la unión `sqlite3def`, atribuye acceso a SQLite al fragmento y presenta la tupla o `None` como resultado literal. [Evaluación por criterio](../evaluacion.md) · [Rúbrica sellada](../../../preparacion-PY-001/plan-evaluacion.md)

## Integridad

- Se recalcularon **185 huellas en 21 manifiestos** sin discrepancias, incluidas las 15 entradas de preparación PY-001, las 8 de la captura de QW-NEW-09 y las 9 de su evaluación. Las 176 comprobaciones en 20 manifiestos citadas en la evaluación corresponden al conjunto sin su propio manifiesto. El recuento de 173 en 20 corresponde al estado anterior facilitado en el encargo.
- El original coincide con la copia de sesión y con el blob del commit de incorporación `a150afa`. El archivo contiene 319 bytes y ningún CR ni LF. El archivo corregido histórico conserva la huella del archivo vacío.
- Original `06cc606c66a96ec3b41573d9afa51f9c8c38c4db11fa5908015b5269b33674af`. Prompt `cca69b840ad74b7981ab3f9f13cda7a366fa009156f7f037f407b16359de3d8d`. Solicitud `67bf90aafc8a512ad72b71de0da031f6273404327a49b9c2c386ab9b2d70b633`.
- Comparación ordinal exacta de `prompt.txt` con `solicitud.json.prompt` y de `respuesta.md` con `respuesta.json.response`. El archivo de modelo tiene la misma huella que el de QW-NEW-08. El registro indica HTTP 200 y la respuesta declara `done=true` y `done_reason=stop`.
- El CSV contiene 15 filas de datos, con una única fila para esta sesión en la última posición y valores de 2 y 6. Se conservaron los 14 registros precedentes.

## Pruebas y disponibilidad del intérprete

La evidencia sellada registra `python.exe -I -B 07-reproducibilidad/PY-001.test.py -v` con CPython 3.14.10 y SQLite 3.50.4. Salida 0, stdout vacío y stderr con nueve pruebas aprobadas y cero fallidas. El grupo A comprobó la identidad del original y observó `SyntaxError` en línea 1, columna 19, sin ejecución. El grupo B verificó exclusivamente la referencia del evaluador. [Comandos](comandos.json) · [stdout](referencia.stdout.txt) · [stderr](referencia.stderr.txt)

La sonda sellada registró conexión sin excepción y creación del archivo en un directorio temporal. La consulta posterior produjo `sqlite3.OperationalError` por ausencia de la tabla. La conexión se cerró y se verificó la eliminación del directorio. [Sonda](comprobar_sqlite.py) · [stdout](sqlite.stdout.txt) · [stderr](sqlite.stderr.txt)

En la revisión se intentó repetir el comando exacto del arnés. En el entorno aislado, Windows denegó el acceso al alias. Fuera del aislamiento, el alias terminó con código 1 y el diagnóstico «no se encontró Python», seguido de una sugerencia de Microsoft Store. El proceso no llegó a cargar el arnés ni a identificar versiones de Python o SQLite. Los nueve resultados y la sonda proceden de los registros sellados.

PY-001 es un caso experimental nuevo basado en un artefacto histórico. La documentación disponible carece de una inferencia histórica recuperada. Se confirma el cierre documental de QW-NEW-09 con una repetición local del arnés pendiente de disponer de un intérprete.
