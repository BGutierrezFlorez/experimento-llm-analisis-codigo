# Cierre complementario de QW-NEW-02

La segunda fecha nominal se comprobó en aislamiento y produjo `Fecha formateada: 05-03-2031`. El [informe de validación sellado](../../validacion-nucleo-reproducible.md) y su [manifiesto de 62 entradas](../manifiesto-validacion-nucleo-sha256.txt) conservan el estado anterior a esta comprobación.

## Fuente y cambio autorizado

La [propuesta archivada](../../sesiones/JAVA-001-QW-NEW-02-01/propuesta-qwen.java) coincide con el SHA-256 de su manifiesto de evaluación antes y después de la prueba. La copia temporal se llamó `JavaHoraActual.java`, de acuerdo con la clase pública. Los dos archivos tienen 1 323 bytes. La comparación byte a byte encontró seis bytes distintos, todos dentro de la sustitución de `" 2026-11-20 "` por `" 2031-03-05 "`. Se conservaron los espacios del literal, la codificación y los finales de línea.

| Artefacto | SHA-256 |
|---|---|
| Propuesta archivada | `d671f6f800e1f60ca97a769bf6d2bd8edca375434fc5e2914a7f4cb5145cd249` |
| Fuente temporal | `f0242d1789c50a01da8797caa6c1e7858575a5fd581153c35d1198a6ad8c9102` |
| Clase compilada | `67d7e1ab4299d0c26ac7fe0cd59b191a6a98be7d37cc4a39a96c9439057fb8c5` |

## Ejecución registrada

El entorno fue OpenJDK Temurin `25.0.5.1+2` LTS y `javac 25.0.5.1`. La ejecución se registró el 27 de noviembre de 2026 en Bogotá, 28 de noviembre en UTC. Los [comandos iniciales](comandos.json) y el [reintento](reintento.json) conservan los argumentos exactos, el directorio temporal, los tiempos UTC y los códigos de salida.

| Paso | Código | Evidencia |
|---|---:|---|
| `java -version` y `javac -version` | `0/0` | [Java](java-version.stderr.txt) · [javac](javac-version.stdout.txt) |
| `javac -encoding UTF-8 -Xlint:all -d classes JavaHoraActual.java`, primer intento | `1` | Error al escribir `.class`. [stderr](compilacion.stderr.txt) |
| Mismo `javac`, reintento sobre la misma copia | `0` | [stdout](compilacion-reintento.stdout.txt) y [stderr](compilacion-reintento.stderr.txt) vacíos. |
| `java -Dstdout.encoding=UTF-8 -cp classes JavaHoraActual` | `0` | [stdout](ejecucion.stdout.txt) coincide con la salida esperada. [stderr](ejecucion.stderr.txt) vacío. |

**Dictamen.** La evidencia previa y este complemento acreditan todas las comprobaciones independientes previstas, incluidas las dos fechas nominales de QW-NEW-02 y las doce plantillas. La copia de 31 archivos fue la composición validada para las plantillas. El dictamen cubre las comprobaciones documentadas del núcleo y no implica aprobación del Issue #27.
