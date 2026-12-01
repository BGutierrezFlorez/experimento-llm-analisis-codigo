# Validación independiente del núcleo reproducible

**Dictamen.** La copia de 31 archivos completa la comprobación de doce plantillas con el ejecutor sellado. Las pruebas de código se acreditan con los registros aislados de la base y los reintentos Java. La copia de 31 ejecutó únicamente el verificador. De las dos fechas nominales archivadas de QW-NEW-02, solo una consta en la validación aislada.

## Inventario

| Alcance | Archivos |
|---|---|
| Base de 22 | Las 22 rutas y SHA-256 de `archivos` en el [inventario original](evidencias-validacion-nucleo/inventario.json), incluidas fuentes, catálogo, ejecutor, arneses, referencias y `package.json`. |
| Copia ampliada de 31 | La misma base más los [nueve prompts con huellas cotejadas](evidencias-validacion-nucleo/huellas-revalidacion-plantillas-31.json). Son la composición ensayada. Su suficiencia para verificar las plantillas no demuestra un mínimo absoluto. |
| Reproducción integral de sesiones | Además requiere fuentes, prompts y solicitudes por sesión, entornos y configuración del modelo, respuestas según autorización, registros de ejecución, evaluaciones, manifiestos y evidencias archivadas. Repetir inferencias requeriría el modelo y el entorno correspondientes. [Plan de entrega](plan-paquete-entrega.md) |

Las dependencias adicionales son los `prompt.txt` de `JS-001-QW-NEW-01-01`, `JAVA-001-QW-NEW-02-01`, `JS-001-QW-NEW-03-01`, `JS-001-QW-NEW-04-01`, `JS-003-QW-NEW-05-01` a `JS-003-QW-NEW-08-01` y `PY-001-QW-NEW-09-01`, bajo `07-reproducibilidad/sesiones/`. El verificador coteja esos nueve prompts byte a byte. Para QW-NEW-10 a QW-NEW-12 comprueba el original y la plantilla.

## Tres comprobaciones de plantillas

| Registro | Archivos | Salida | Resultado observado |
|---|---:|---:|---|
| Original | 22 | 1 | Se detuvo por ausencia de `JS-001-QW-NEW-01-01/prompt.txt`. [Diagnóstico](evidencias-validacion-nucleo/plantillas-nucleo-22.stderr.txt) |
| Copia previa ampliada | 31 | 0 | Doce plantillas verificadas, nueve prompts idénticos y tres comprobaciones de original y plantilla. [stdout](evidencias-validacion-nucleo/plantillas-copia-31.stdout.txt) · [stderr](evidencias-validacion-nucleo/plantillas-copia-31.stderr.txt) |
| Copia nueva autorizada | 31 | 0 | Doce plantillas y nueve cotejos byte a byte confirmados. [Registro nuevo](evidencias-validacion-nucleo/revalidacion-plantillas-31.md) · [Huellas](evidencias-validacion-nucleo/huellas-revalidacion-plantillas-31.json) |

Las dos primeras invocaciones, con PowerShell 7.7.0, conservan `argv`, directorios absolutos y salidas. La nueva usó `pwsh -NoProfile -NonInteractive -File './07-reproducibilidad/Invoke-JS001Comprension.ENM-001.ps1' -VerifyTemplates` desde la copia temporal `plantillas-31-revalidacion-9b08ac70aecd423cb66684cc5e0122b8`. Su versión específica de PowerShell y archivos separados de stdout y stderr no se archivaron. [Comandos de las dos primeras invocaciones](evidencias-validacion-nucleo/comandos-plantillas-java.json)

## Comprobaciones de código

Los IDs de la tabla identifican el comando **exacto** como `argv` en [comandos-nucleo.json](evidencias-validacion-nucleo/comandos-nucleo.json) y [comandos-plantillas-java.json](evidencias-validacion-nucleo/comandos-plantillas-java.json). Esos registros incluyen el ejecutable absoluto, el directorio aislado y las rutas de stdout y stderr. El entorno registrado fue Windows con PowerShell anfitrión 5.1.26100.9818, Node.js 26.13.1, Python 3.15.2 con SQLite 3.53.4 y OpenJDK Temurin 25.0.5.1+2 con javac 25.0.5.1. JS y Python se ejecutaron en `nucleo-qw-qa-08vp0d2k/nucleo-22`. Java se ejecutó en `trabajo-java/<variante>`, primero bajo `nucleo-qw-qa-08vp0d2k` y en los reintentos bajo `nucleo-qw-qa-portable-28414c3b45314a86856817c0cfb01d37`.

| ID del registro | Esperado según la referencia | Observado en aislamiento |
|---|---|---|
| `js001-suite` | 16 aprobadas | `0`, 16 aprobadas, 0 fallidas. Coincide. [stdout](evidencias-validacion-nucleo/js001-suite.stdout.txt) |
| `js003-suite` | 18 aprobadas y 3 TODO | `0`, 18 aprobadas, 0 fallidas, 3 TODO. Coincide. [stdout](evidencias-validacion-nucleo/js003-suite.stdout.txt) |
| `py-original-ast` | Error sintáctico del original en línea 1 | `1`, `SyntaxError` al analizar el AST. El archivo original no se ejecutó. [stderr](evidencias-validacion-nucleo/py-original-ast.stderr.txt) |
| `py-referencia` | 9 aprobadas | `0`, `Ran 9 tests` y `OK`. Coincide el resultado en Python 3.15.2, con SQLite sintético y dobles. [stderr](evidencias-validacion-nucleo/py-referencia.stderr.txt) |
| `java-original-reintento`, `java-original-ejecutar` | Compila con advertencia y produce una salida funcional incorrecta | `0/0`, advertencia `[static]` y descripción del formateador. Coincide. El insumo fue la copia archivada del original, con fecha literal distinta de la fuente actual. [Diagnóstico](evidencias-validacion-nucleo/java-original-reintento.stderr.txt) · [stdout](evidencias-validacion-nucleo/java-original-ejecutar.stdout.txt) |
| `java-historica-compilar` | Fallo de compilación por identificador | `1`, `cannot find symbol` para `fechaEspecifica`. Coincide. [stderr](evidencias-validacion-nucleo/java-historica-compilar.stderr.txt) |
| `java-evaluador-reintento`, `java-evaluador-ejecutar` | Fecha fija correcta y fecha del sistema | `0/0`, fecha fija `20-11-2026` y fecha local `27-11-2026`. La fecha local depende del día de ejecución. [stdout](evidencias-validacion-nucleo/java-evaluador-ejecutar.stdout.txt) |
| `java-estructurada-reintento`, `java-estructurada-ejecutar` | QW-NEW-02, dos fechas nominales correctas en la sesión archivada | `0/0`, `Fecha formateada: 20-11-2026`. No consta una segunda ejecución aislada con `2031-03-05`. [stdout aislado](evidencias-validacion-nucleo/java-estructurada-ejecutar.stdout.txt) · [Evaluación archivada](sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md) |

Los primeros intentos de compilar el original, la propuesta estructurada y la corrección del evaluador devolvieron `1` por errores de escritura de `.class`. Se conservan con sus diagnósticos. Los reintentos confirmaron los resultados de la tabla. El fallo de la propuesta histórica sí fue un diagnóstico de código.

## Integridad y pendiente

Se cotejaron 266 entradas de 30 manifiestos originales y las 324 huellas del registro inicial, incluidos los ejecutores sellados. Se comprobaron los artefactos básicos de 12 sesiones, los 18 registros CSV y el área de preparación vacía. Las evidencias de esta validación se sellan por separado en el [manifiesto independiente](evidencias-validacion-nucleo/manifiesto-validacion-nucleo-sha256.txt).

Para acreditar la segunda fecha de QW-NEW-02 en aislamiento queda pendiente la autorización de una comprobación adicional sobre una copia temporal de la propuesta. El resultado esperado es `05-03-2031` y consta en la sesión archivada. Este cierre no repitió comprobaciones ni incorporó respuestas restringidas.
