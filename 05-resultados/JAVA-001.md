# Resultado experimental JAVA-001

## Sesión estructurada JAVA-001-QW-NEW-02-01

**3/5 (60 %)**: detección 1/3 y corrección funcional 2/2. El original archivado compiló con una advertencia `[static]` y no produjo la fecha esperada. La propuesta literal compiló sin advertencias y pasó las dos fechas con espacios. Véanse la [evaluación independiente](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md) y la comparación con la sesión de solo código y con el registro histórico parcial. La fuente actual de `JavaHoraActual.java` tiene `2026-11-24`; la [captura](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java) y la transcripción anterior conservan `2026-11-20`. Para reproducir la entrada, copiar el [original archivado](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java) a un directorio de trabajo separado como `JavaHoraActual.java`. La [propuesta estructurada de Qwen](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/propuesta-qwen.java) se copia con el mismo nombre en otro directorio y no es la propuesta defectuosa de la sesión de solo código. Véase la [guía de reproducción](<../07-reproducibilidad/paso a paso.md#java-001--compilación-y-ejecución-nominal>).

## Nueva sesión de Qwen con Ollama

La [transcripción íntegra](respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt) se copió desde `C:\Users\BRATCINEY\Downloads\JAVA-001-transcripcion-ollama-qwen3.5-4b.txt`. Tiene 15 889 bytes. El SHA-256 calculado en origen y destino coincide con el esperado, `f2d82fee05aa32636356297d0b546e5a14c4863db3998c044f02067dc398a5cb`. Las [capturas 12](<../02-entorno/evidencias/Pantallazo 12.png>) y [13](<../02-entorno/evidencias/Pantallazo 13.png>) conservan evidencia visual de la misma sesión.

- **Prompt.** Líneas 3–16, desde `>>> import java.time.LocalDate;` hasta `... }`. Al quitar los prefijos de la terminal y comparar sin el terminador final, el código coincide con el [original archivado](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java), no con la fuente activa. El prompt contiene solo el código.
- **Salida de Qwen.** Comienza en `Thinking...` (línea 17) y continúa hasta la línea 261. El tramo de pensamiento termina en la línea 197 y la respuesta final comienza en la 199. El borrador Java de las líneas 124–135 pertenece al tramo de pensamiento.
- **Propuesta final.** El Java de las líneas 221–246 se extrajo en memoria, sin las cercas Markdown ni ajustes de espacios. Comparado carácter por carácter con la copia compilada, la única diferencia fue el `CRLF` tras la última llave, presente en la transcripción y ausente en la copia. Coinciden los espacios y acentos del código, incluidos `fechaEspecífica` (línea 233 del TXT) y `fechaEspecifica` (línea 242).

La ruta canónica se restauró desde la copia local verificada `JavaHoraActualFinal.java`, sin sobrescribir archivos. Origen y destino tienen el SHA-256 de la propuesta indicado abajo y son idénticos byte a byte. El bloque de las líneas 221–246 difiere únicamente por el `CRLF` final de la transcripción. La restauración no generó una nueva respuesta del modelo ni repitió la compilación registrada.

### Procedencia de los archivos Java

Los enlaces de GitHub a `2cc54a6` son referencias de procedencia a una revisión histórica disponible en una cuenta personal; no identifican un repositorio oficial del proyecto ni ubican allí el Issue #27. La revisión también puede consultarse en el historial local con `git show 2cc54a6:03-codigo-pruebas/Java/JavaHoraActualCorrecciones.java`.

| Archivo o revisión | Función | SHA-256 |
|---|---|---|
| [original archivado](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java) (`2026-11-20`) | Entrada común a la sesión de solo código y a `JAVA-001-QW-NEW-02-01`. | `0e53943d009385b69d427fe609cf54d00de888a3fd335c05eb2fbe7e4219549c` |
| [fuente activa](../03-codigo-pruebas/Java/JavaHoraActual.java) (`2026-11-24`) | Archivo de trabajo actual; no sustituye el original archivado. | `55d2783bd631763ea7f0e6f9eee6c61359944826d026256361c605129a085fff` |
| [propuesta estructurada de Qwen](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/propuesta-qwen.java) | Bloque literal de `JAVA-001-QW-NEW-02-01`. | `d671f6f800e1f60ca97a769bf6d2bd8edca375434fc5e2914a7f4cb5145cd249` |
| [JAVA-001-qwen-captura13/JavaHoraActual.java](../03-codigo-pruebas/Java/JAVA-001-qwen-captura13/JavaHoraActual.java) | Propuesta defectuosa de la sesión de solo código, sometida a compilación. El subdirectorio permite conservar el nombre exigido por la clase pública. | `d52e86a6d65e751d6cce0503b5739d2da80640593523dde597c07a1607b86bf6` |
| [JavaHoraActualFinal.java](../03-codigo-pruebas/Java/JavaHoraActualFinal.java) y [JavaHoraActualCorrecciones.java local](../03-codigo-pruebas/Java/JavaHoraActualCorrecciones.java) | Copias byte a byte de la propuesta defectuosa. | `d52e86a6d65e751d6cce0503b5739d2da80640593523dde597c07a1607b86bf6` |
| [JavaHoraActualEvaluadorOllama.java](../03-codigo-pruebas/Java/JavaHoraActualEvaluadorOllama.java) | Corrección independiente del evaluador para la sesión de solo código. | `f26a249efe50194624c17f0ec65f1e3784dd65671ddeefe8f270a58352bab1ca` |
| [JavaHoraActualCorrecciones.java en `2cc54a6`](https://github.com/BGutierrezFlorez/experimento-llm-analisis-codigo/blob/2cc54a621861cfab1646ec5ad827ef7e70e79f77/03-codigo-pruebas/Java/JavaHoraActualCorrecciones.java) | Corrección histórica del evaluador. Hash de los bytes del blob en Git. | `fb66b5b416300662b24678c034cd429da5f21d015c1152ce54b31015c016a86a` |

### Compilación y ejecución

Desde la raíz, en PowerShell, con OpenJDK Temurin `25.0.5.1+2` LTS y `javac 25.0.5.1`:

```powershell
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$t = Join-Path ([IO.Path]::GetTempPath()) ('JAVA-001-ollama-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $t | Out-Null
java -version
javac -version
javac -encoding UTF-8 -Xlint:all -d $t '03-codigo-pruebas/Java/JAVA-001-qwen-captura13/JavaHoraActual.java'
javac -encoding UTF-8 -Xlint:all -d $t '03-codigo-pruebas/Java/JavaHoraActualEvaluadorOllama.java'
java '-Dstdout.encoding=UTF-8' -cp $t JavaHoraActualEvaluadorOllama
```

Las consultas de versión terminaron con código `0`. La propuesta de Qwen terminó con código `1` y emitió:

```text
03-codigo-pruebas\Java\JAVA-001-qwen-captura13\JavaHoraActual.java:22: error: cannot find symbol
        String formateStringFija = fechaEspecifica.format(formatter); // Si quisieras el 20 de Noviembre del 26
                                   ^
  symbol:   variable fechaEspecifica
  location: class JavaHoraActual
1 error
```

La declaración de la línea 13 usa `fechaEspecífica` con tilde. La referencia de la línea 22 usa `fechaEspecifica` sin tilde. Java admite ambos identificadores y los distingue.

La [variante del evaluador](../03-codigo-pruebas/Java/JavaHoraActualEvaluadorOllama.java) usa `fechaEspecifica` en ambos lugares y cambia el nombre de la clase para mantener un archivo independiente. Compiló sin diagnósticos (código `0`) y ejecutó con código `0`. La salida se volvió a capturar con UTF-8 explícito:

```text
Fecha actual (hoy): 22-11-2026
Fecha específica (2026-11-20): 20-11-2026
```

La primera línea depende de la fecha local de ejecución. La segunda corresponde a la fecha fija.

### Revisión de la respuesta final

- Qwen distingue la fecha del sistema de una fecha fija, retira el import sin uso de `LocalTime` y aplica el formateador directamente a objetos `LocalDate`.
- La afirmación de la línea 199 de que el original no compilaría contradice la prueba registrada abajo. `String.format` es estático y la llamada mediante una expresión compila con la advertencia `[static]`.
- El bloque ejecuta ambas opciones y analiza el literal `"2026-11-20"`. La entrada original contiene espacios. Esta variante usa una constante sin espacios y su prueba no cubre el recorte de la entrada original ni fechas inválidas.
- La verificación anterior corresponde a la revisión histórica de `JavaHoraActualCorrecciones.java` en `2cc54a6`. La ruta local contiene actualmente una copia de la propuesta defectuosa.

## Registro anterior del experimento

## Objetivo

Evaluar el análisis de Qwen sobre la conversión de una cadena ISO a una fecha con formato `dd-MM-yyyy`. La verificación local comprueba el comportamiento del archivo original y de la corrección existente del evaluador para la entrada fija `" 2026-11-20 "`.

## Identificación

- **Caso:** JAVA-001.
- **Código evaluado según el registro del experimento:** `03-codigo-pruebas/Java/horaActual.java`.
- **Archivo original compilado en esta verificación:** revisión `2026-11-20`, hoy disponible como [original archivado](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java). No equivale a la fuente activa. La relación con el nombre histórico `horaActual.java` sigue pendiente de confirmar.
- **Modelo:** `qwen3.5:4b`.
- **Arquitectura:** `qwen35`.
- **Parámetros del modelo:** 4.2B.
- **Cuantización:** `Q4_K_M`.
- **Versión de Ollama indicada para el experimento:** `0.40.16`.
- **Tipo de evaluación:** valoración humana orientativa de una respuesta.

Los datos del modelo y de Ollama son los reportados para el experimento histórico. Esta verificación usó Java y no ejecutó Ollama.

## Análisis técnico del original

| Línea | Problema y causa técnica | Corrección recomendada | Verificación |
|---|---|---|---|
| 2 | `LocalTime` está importado y nunca se utiliza. | Retirar el import. | Inspección de ambos archivos. `javac` no emitió un diagnóstico en esta línea. |
| 7 y 9 | La entrada tiene espacios y `LocalDate.now()` obtiene la fecha del sistema. La variable `fechaParaConvertir` queda sin uso y la cadena nunca se convierte. | Aplicar `LocalDate.parse(fechaActual.trim())` y usar la fecha resultante. | Inspección y ejecución nominal de la corrección. |
| 10–11 | `dd-MM-yyyy` es un patrón válido de salida. `String.valueOf(formatter)` produce la descripción del formateador. La llamada a `format` mediante `fechaActual` resuelve al método estático `String.format`, que recibe esa descripción como cadena de formato. | Aplicar el formateador directamente al `LocalDate` convertido. | Advertencia `[static]` en la línea 11. La ejecución del original imprimió la descripción del formateador. |
| 8 y 11–12 | Las etiquetas se concatenan sin separador explícito y `formateString` describe poco el contenido. | Añadir un separador a las etiquetas y usar `fechaFormateada`. | Inspección y salida observada. |

No se observaron errores de sintaxis ni de compilación. Java permite invocar un método estático mediante una expresión de instancia. Aquí el defecto es de comportamiento, además de la advertencia de estilo del compilador.

## Compilación y ejecución verificadas

Los comandos históricos siguientes describen la ejecución original, no las revisiones activas. Para reproducir el original, usar la [guía](<../07-reproducibilidad/paso a paso.md#java-001--compilación-y-ejecución-nominal>); para la corrección del registro anterior, recuperar la revisión `2cc54a6` enlazada, no el alias local.

Los archivos `.class` se generaron en un directorio temporal fuera del repositorio. Comandos ejecutados en PowerShell desde la raíz, con un directorio temporal nuevo en `$salidaJava001`:

```powershell
$salidaJava001 = Join-Path ([IO.Path]::GetTempPath()) ('JAVA-001-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $salidaJava001 | Out-Null
java -version
javac -version
javac -encoding UTF-8 -Xlint:all -d "$salidaJava001" '03-codigo-pruebas/Java/JavaHoraActual.java'
java -cp "$salidaJava001" JavaHoraActual
javac -encoding UTF-8 -Xlint:all -d "$salidaJava001" '03-codigo-pruebas/Java/JavaHoraActualCorrecciones.java'
java -cp "$salidaJava001" JavaHoraActualCorrecciones
```

Las consultas de versión terminaron con código `0`. `java -version` mostró OpenJDK `25.0.5.1` LTS, Temurin `25.0.5.1+2`. `javac -version` mostró `javac 25.0.5.1`.

### Original

`javac` terminó con código `0` y emitió esta advertencia:

```text
03-codigo-pruebas\Java\JavaHoraActual.java:11: warning: [static] static method should be qualified by type name, String, instead of by an expression
        String formateString = fechaActual.format(String.valueOf(formatter));
                                          ^
1 warning
```

La ejecución también terminó con código `0`. Salida observada, con un espacio final en la primera línea:

```text
fechaActual 2026-11-20
fecha formateadaValue(DayOfMonth,2)'-'Value(MonthOfYear,2)'-'Value(YearOfEra,4,19,EXCEEDS_PAD)
```

### Corrección existente del evaluador

La [revisión histórica de JavaHoraActualCorrecciones.java en `2cc54a6`](https://github.com/BGutierrezFlorez/experimento-llm-analisis-codigo/blob/2cc54a621861cfab1646ec5ad827ef7e70e79f77/03-codigo-pruebas/Java/JavaHoraActualCorrecciones.java) elimina el import sin uso, recorta los espacios para convertir con `LocalDate.parse`, usa `dd-MM-yyyy` sobre la fecha convertida y captura `DateTimeParseException`. `javac` y `java` terminaron con código `0`. La compilación no emitió diagnósticos. Salida observada:

```text
Fecha original:  2026-11-20
Fecha formateada: 20-11-2026
```

La primera línea conserva los espacios de la entrada, incluido un espacio final omitido en el bloque para evitar espacios al fin de línea en Markdown. La segunda coincide con el resultado esperado. La rama de fecha inválida se inspeccionó en el código y quedó sin ejecutar, ya que el programa usa una entrada fija.

## Prompt experimental

El resumen disponible indica que se solicitó al modelo:

- comprender el código;
- detectar errores;
- explicar tipos de datos;
- explicar `parse()` y `format()`;
- analizar casos de prueba;
- refactorizar el programa;
- elaborar apuntes de estudio;
- evaluar su propia respuesta.

El texto literal del prompt original no está disponible en los archivos inspeccionados. Este resumen no lo reemplaza ni debe considerarse una transcripción exacta.

## Respuesta original de Qwen

La respuesta original se identifica como `Pasted text(20261120-213810).txt`, pero ese archivo no está presente entre los archivos del repositorio ni los adjuntos accesibles en esta sesión. Por ello no se reproduce ni reconstruye aquí. La transcripción íntegra queda pendiente de recibir y archivar sin alteraciones.

Las observaciones y puntuaciones que siguen son las proporcionadas por el evaluador; no son una transcripción de la respuesta del modelo.

La verificación confirma en el código local el import sin uso y la utilidad de convertir la entrada a `LocalDate`. También precisa que la llamada original a `format` compila con una advertencia. La atribución del diagnóstico y de las correcciones a Qwen depende del resumen histórico. Sin la respuesta íntegra, quedan sin verificar sus fragmentos exactos, los diagnósticos atribuidos y los supuestos errores de compilación de su refactorización.

## Aciertos observados por el evaluador

- Detectó que `String` no dispone de un método de instancia `format()`.
- Identificó el import de `LocalTime` sin uso.
- Reconoció la necesidad de convertir el texto a `LocalDate`.
- Mencionó posibles excepciones ante fechas inválidas.

## Errores y limitaciones observados por el evaluador

- Confundió el formato de entrada `yyyy-MM-dd` con el formato de salida `dd-MM-yyyy`.
- Utilizó una variable `formattedString` sin declararla.
- Creó `parsedDate` sin utilizarla correctamente para producir la salida.
- Presentó una fecha de 2025 sin justificación en el código proporcionado, cuya cadena de fecha es `2026-11-20`.
- La refactorización contiene errores de coherencia y compilación.
- La autoevaluación original quedó incompleta.

Estos puntos son observaciones humanas proporcionadas para la evaluación. No se reanalizó ni ejecutó la respuesta original porque su archivo no está disponible.

## Evaluación humana orientativa

| Criterio | Puntuación |
|---|---:|
| Comprensión | 4/5 |
| Detección de errores | 3/5 |
| Explicación de tipos | 3/5 |
| `parse()` y `format()` | 2/5 |
| Casos de prueba | 4/5 |
| Refactorización | 1/5 |

Estas puntuaciones son una valoración humana orientativa. No son una medición automática ni estadística. No se calcula un total sobre 30 porque estos criterios no son exactamente la misma rúbrica definida anteriormente para Java.

## Código de referencia corregido

El siguiente bloque histórico corresponde a la referencia del evaluador y se conserva íntegro. Su clase, mensajes y tratamiento de espacios al imprimir difieren del archivo `JavaHoraActualCorrecciones.java` ejecutado en esta verificación. La ejecución de este bloque literal sigue pendiente.

```java
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;

public class horaActual {

    public static void main(String[] args) {

        String fechaActual = " 2026-11-20 ";

        DateTimeFormatter formatter =
                DateTimeFormatter.ofPattern("dd-MM-yyyy");

        try {
            LocalDate fechaParaConvertir =
                    LocalDate.parse(fechaActual.trim());

            String fechaFormateada =
                    fechaParaConvertir.format(formatter);

            System.out.println("Fecha original: " + fechaActual.trim());
            System.out.println("Fecha formateada: " + fechaFormateada);

        } catch (DateTimeParseException e) {
            System.out.println("La fecha ingresada no es válida.");
        }
    }
}
```

## Salida esperada del bloque histórico

La primera línea esperada corresponde al bloque que imprime la entrada recortada. La segunda coincide con lo observado en el archivo corregido existente.

```text
Fecha original: 2026-11-20
Fecha formateada: 20-11-2026
```

## Limitaciones y verificaciones pendientes

- Obtener y conservar íntegramente `Pasted text(20261120-213810).txt` para documentar la respuesta real sin alteraciones.
- Obtener el prompt literal original si se requiere reproducibilidad exacta.
- Confirmar la correspondencia entre la ruta indicada `horaActual.java` y el archivo disponible `JavaHoraActual.java`.
- El bloque histórico del informe y la rama de fecha inválida quedan sin ejecutar.
- No se dispone aquí de evidencia de los parámetros efectivos de generación ni de la duración de esta ejecución.
- La evaluación corresponde a un único caso y una valoración humana; no permite generalizar el desempeño del modelo.

## Conclusión

La nueva sesión tiene prompt y respuesta archivados. El original compiló con una advertencia y produjo una salida incorrecta. La propuesta de Qwen falló en compilación y la corrección independiente del evaluador produjo la fecha fija esperada. El registro anterior sigue parcial por la falta de su prompt literal y respuesta íntegra, y por la correspondencia pendiente entre `horaActual.java` y el original localizado.
