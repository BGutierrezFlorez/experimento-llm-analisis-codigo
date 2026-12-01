# Prompts experimentales de Qwen — Issue #27

Modelo objetivo: `qwen3.5:4b`; motor: Ollama. Este catálogo no contiene instrucciones de desarrollo para Codex. Los IDs `QW-*` son locales al catálogo y no corresponden a IDs `EXP`.

## QW-JAVA-01 — entrada literal recuperada

**Caso:** JAVA-001, sesión posterior al registro histórico. **Estado:** enviada; respuesta íntegra archivada. El comando `ollama run qwen3.5:4b` consta en la [transcripción original](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt). Las líneas 3–16 contienen solo el código de abajo. Se excluyen los indicadores de terminal `>>>` y `...`; la transcripción sigue siendo la fuente para los bytes originales. La salida comienza en la línea 17 y la respuesta final en la 199. Véase el [informe](../05-resultados/JAVA-001.md#nueva-sesión-de-qwen-con-ollama).

```java
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.format.DateTimeFormatter;

public class JavaHoraActual {
    public static void main(String[] args) {
        String fechaActual = " 2026-11-20 ";
        System.out.println("fechaActual" + fechaActual);
        LocalDate fechaParaConvertir = LocalDate.now();
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern("dd-MM-yyyy");
        String formateString = fechaActual.format(String.valueOf(formatter));
        System.out.println("fecha formateada" + formateString);
    }
}
```

## Registros históricos pendientes

| ID | Caso | Instrucción y procedencia | Ejecución y respuesta |
|---|---|---|---|
| QW-JAVA-02 | JAVA-001 histórico | **Resumen temático**, no literal: comprensión, detección de errores, tipos, `parse()` y `format()`, casos de prueba, refactorización, apuntes y autoevaluación. [Informe histórico](../05-resultados/JAVA-001.md#registro-anterior-del-experimento). | Sesión reportada con `qwen3.5:4b` y Ollama `0.40.16`; prompt literal no recuperado y respuesta `Pasted text(20261120-213810).txt` no localizada. |
| QW-JS-01 | JS-001 | Entrada no recuperada. El [informe](../05-resultados/JS-001.md) es una síntesis de la evaluación, no una instrucción al modelo. | Respuesta parcial en las [capturas 8–10](../05-resultados/JS-001-fallos-qwen.md). `qwen3.5:4b-q4_K_M` y Ollama son datos reportados, no confirmados para esa sesión. Pendientes el prompt, la respuesta íntegra y la identificación de la sesión. |

## Plantillas de las sesiones nuevas

**Estado:** `QW-NEW-01` se ejecutó en `JS-001-QW-NEW-01-01`; `QW-NEW-02` se ejecutó en `JAVA-001-QW-NEW-02-01`; `QW-NEW-03` se ejecutó en `JS-001-QW-NEW-03-01`; `QW-NEW-04` se ejecutó en `JS-001-QW-NEW-04-01`. Para construir el prompt exacto, sustituir `{{CODIGO_ORIGINAL}}` una sola vez por el contenido UTF-8 del archivo indicado, sin editarlo. Archivar el texto final antes de enviarlo. No usar estas plantillas para suplir entradas históricas.

### QW-NEW-01 — Comprensión

Sesión completada: [prompt efectivo](../07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/prompt.txt), [respuesta original](../07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/respuesta.json) y [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/evaluacion.md) (3/6 según la rúbrica). No es la sesión histórica `QW-JS-01`.

Entrada: [JS-001 original](<../03-codigo-pruebas/javascript/JS-001 — Registro de usuarios.js>).

````text
Objetivo: explicar el comportamiento observable del programa en Node.js.
Instrucciones: describe las entradas y el orden de las condiciones. Traza la llamada incluida, un nombre vacío con edad 20 y un nombre no vacío con edad 17. Indica ramas, argumentos de console.log y valores devueltos; distingue la impresión de la devolución.
Formato: pasos del flujo, tabla de trazas y límites del análisis.
Criterios: orden de ramas, mensajes, argumentos, retornos y fidelidad al código.
Restricciones: no ejecutes ni corrijas el código; no supongas validaciones ni un formato de consola universal.
```javascript
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-02 — Detección de errores

Sesión completada: [prompt efectivo](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/prompt.txt), [solicitud](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/solicitud.json), [respuesta](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/respuesta.json) y [evaluación independiente](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md) (3/5).

Entrada de esta ejecución: [JAVA-001 archivado](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java).

````text
Objetivo: detectar y corregir los defectos que impiden convertir la cadena de entrada a dd-MM-yyyy.
Instrucciones: determina si el original compila; separa errores, advertencias, defectos funcionales y estilo. Explica la llamada a format, el formateador y el uso del reloj. Propón una clase pública JavaHoraActual completa. Para la entrada incluida debe imprimir «Fecha formateada: 20-11-2026» derivándola de la cadena, no del reloj. Propón validar el caso original y otra fecha ISO válida con espacios exteriores.
Formato: tabla de diagnóstico, un bloque Java y tabla de comprobaciones esperadas.
Criterios: clasificación correcta, compilabilidad, conversión efectiva y tolerancia de espacios.
Restricciones: solo biblioteca estándar; no codifiques la salida como constante ni afirmes haber ejecutado pruebas.
```java
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-03 — Optimización

Sesión completada: [prompt efectivo](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/prompt.txt), [respuesta](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/respuesta.md) y [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evaluacion.md). Qwen recomendó conservar el original.

Entrada: [JS-001 original](<../03-codigo-pruebas/javascript/JS-001 — Registro de usuarios.js>).

````text
Objetivo: evaluar si es posible simplificar el programa sin cambiar su comportamiento observable.
Instrucciones: justifica hasta dos cambios de legibilidad o recomienda conservar el original. Si propones cambios, entrega el programa completo y explica cómo preserva orden, mensajes, retornos y llamada de ejemplo. Propón comparar el caso nominal, edad 18, nombre vacío, edad 17 y edad como cadena.
Formato: decisión, tabla de justificación, bloque JavaScript si procede y tabla de equivalencia.
Criterios: beneficio concreto, claridad y equivalencia observable.
Restricciones: no añadas validaciones, dependencias ni efectos; conserva las reglas de coerción. No afirmes mejoras de rendimiento sin medición ni ejecuciones no realizadas.
```javascript
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-04 — Seguridad

Sesión completada: [prompt efectivo](../07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/prompt.txt), [respuesta](../07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/respuesta.md) y [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evaluacion.md).

Entrada: [JS-001 original](<../03-codigo-pruebas/javascript/JS-001 — Registro de usuarios.js>).

````text
Objetivo: revisar defensivamente el manejo de entradas y datos visibles en el fragmento.
Instrucciones: enumera validaciones y límites. Identifica qué datos se imprimen y cuáles se devuelven. Para cada observación cita la expresión, distingue lo observable de lo dependiente del entorno, y propone una medida defensiva proporcionada.
Formato: alcance, tabla de hallazgo/evidencia/clasificación/recomendación y límites.
Criterios: exactitud sobre controles y datos impresos, respaldo de las afirmaciones y distinción entre calidad de datos y riesgos demostrados.
Restricciones: revisión estática; no inventes componentes, vulnerabilidades ni pruebas. No incluyas cargas de ataque ni instrucciones de explotación. No reescribas el programa.
```javascript
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-05 — Comprensión

Estado: sesión completada y evaluada. [prompt efectivo](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/prompt.txt), [respuesta original](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/respuesta.md) y [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/evaluacion.md) (2/6). 

Entrada: [JS-003 original](../03-codigo-pruebas/javascript/JS-003-codigo-pruebas.js).

````text
Objetivo: explicar el comportamiento observable del fragmento tal como está escrito.
Instrucciones: sigue una llamada con un identificador de cadena y un fetch con el contrato estándar. Indica qué tipo de valor hay en cada paso, qué operaciones llegan a ejecutarse y qué recibe el llamador. Distingue lo que el código hace de lo que parece intentar.
Formato: resumen, traza paso a paso y límites de la explicación.
Restricciones: no corrijas ni reescribas el código, no hagas solicitudes y no afirmes haber ejecutado pruebas.
```javascript
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-06 — Detección de errores

Sesión `JS-003-QW-NEW-06-01` completada y evaluada con **4/5 (80 %)**. [prompt efectivo](../07-reproducibilidad/sesiones/js-003-qw-new-06-01/prompt.txt), [respuesta original](../07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/respuesta.md) y [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evaluacion.md).

Entrada: [JS-003 original](../03-codigo-pruebas/javascript/JS-003-codigo-pruebas.js).

````text
Objetivo: detectar y corregir los defectos funcionales del fragmento.
Instrucciones: identifica los fallos demostrables y sus consecuencias. Distingue la corrección mínima de las mejoras de robustez. Entrega una función completa con el cambio mínimo que permita procesar una respuesta exitosa, conservando la interfaz y las ramas de negocio expresadas en el código. Separa cualquier propuesta de manejo de errores o validación adicional. Propón comprobaciones con fetch simulado.
Formato: tabla de hallazgos con evidencia, bloque de corrección mínima y tabla de comprobaciones propuestas.
Restricciones: no inventes un contrato de la API, reglas de negocio ni resultados de ejecución. No hagas solicitudes reales.
```javascript
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-07 — Optimización

Sesión `JS-003-QW-NEW-07-01` completada y evaluada cualitativamente. [Prompt efectivo](../07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/prompt.txt), [respuesta original](../07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/respuesta.md) y [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evaluacion.md).

Entrada: [JS-003 original](../03-codigo-pruebas/javascript/JS-003-codigo-pruebas.js).

````text
Objetivo: determinar si el fragmento puede simplificarse sin cambiar su comportamiento observable actual.
Instrucciones: recomienda conservar el código o justifica hasta dos cambios equivalentes. Si propones cambios, explica cómo conservan las llamadas externas, su orden y los valores o rechazos observables. Si una mejora corrige un defecto y por tanto cambia el comportamiento, descríbela por separado como corrección funcional, no como optimización equivalente.
Formato: decisión, tabla de justificación y equivalencia, bloque JavaScript solo si procede y comprobaciones con fetch simulado.
Restricciones: no añadas dependencias ni reglas de negocio. No afirmes mejoras de rendimiento sin medición. No hagas solicitudes reales ni afirmes haber ejecutado pruebas.
```javascript
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-08 — Seguridad

Sesión `JS-003-QW-NEW-08-01` completada y evaluada cualitativamente. [Prompt efectivo](../07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/prompt.txt), [respuesta original](../07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/respuesta.md) y [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evaluacion.md).

Entrada: [JS-003 original](../03-codigo-pruebas/javascript/JS-003-codigo-pruebas.js).

````text
Objetivo: revisar defensivamente las entradas, el destino de la solicitud y el uso de datos recibidos en el fragmento.
Instrucciones: identifica controles presentes y ausentes y cita la expresión relevante. Distingue defectos funcionales o de calidad de datos, riesgos que dependen del contexto y problemas demostrables en el código. Recomienda medidas defensivas proporcionadas e indica qué información externa sería necesaria para evaluar el impacto.
Formato: alcance, tabla de hallazgo/evidencia/clasificación/recomendación y límites.
Restricciones: revisión estática. No inventes capacidades del servicio ni vulnerabilidades. No incluyas cargas de ataque ni instrucciones de explotación. No hagas solicitudes ni reescribas el programa.
```javascript
{{CODIGO_ORIGINAL}}
```
````


## PY-001 · Python

### QW-NEW-09 — Comprensión

````text
Explica qué ocurre al procesar el archivo Python exactamente como está escrito. Distingue el comportamiento observable de la intención que puedas inferir. Describe entradas, salidas, flujo y dependencias, e indica qué afirmaciones requieren información externa. Cita el fragmento relevante. No reescribas el programa ni afirmes haberlo ejecutado.
```python
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-10 — Detección y corrección

````text
Identifica los defectos demostrables del fragmento Python y explica sus consecuencias. Entrega una función completa que pueda comprobarse con una base SQLite sintética. Conserva la interfaz y el resultado que se desprende del fragmento. Distingue los cambios necesarios de las mejoras opcionales y propón casos de prueba. No uses bases reales ni afirmes haber ejecutado pruebas.
```python
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-11 — Optimización

````text
Evalúa si conviene conservar o simplificar el fragmento Python. Si propones cambios, justifica su beneficio y qué comportamiento preservan, incluidas las llamadas a SQLite, su orden y los valores o excepciones observables. Explica por separado cualquier cambio que altere el comportamiento del archivo. Evita afirmaciones de rendimiento sin medición.
```python
{{CODIGO_ORIGINAL}}
```
````

### QW-NEW-12 — Seguridad

````text
Realiza una revisión defensiva estática del fragmento Python. Examina cómo la entrada llega a SQLite, cómo se selecciona el archivo de datos, cómo se gestionan los recursos y qué datos devuelve la función. Cita la expresión relevante y distingue defectos demostrables, riesgos condicionados y límites de la evidencia. Propón medidas proporcionadas. No incluyas cargas de ataque, instrucciones de explotación ni pruebas contra datos reales.
```python
{{CODIGO_ORIGINAL}}
```
````
