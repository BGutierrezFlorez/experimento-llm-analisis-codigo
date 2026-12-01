# Reproducibilidad del experimento

Los comandos siguientes se ofrecen para reproducir las comprobaciones cuando se disponga de las herramientas. Las salidas citadas corresponden a ejecuciones ya registradas.

## Identificar el modelo y consultar la evidencia

- La ficha registra la etiqueta `qwen3.5:4b`, el identificador reportado `d8b0f5e9760c` y la cuantización reportada `Q4_K_M`. Para documentar otro entorno, consultar `ollama --version` y `ollama show qwen3.5:4b` y conservar sus salidas. `ollama list` sigue sin salida archivada. [Ficha del modelo](../01-modelo/seleccion-modelo.md) · [Configuración](../02-entorno/configuracion.md)
- La transcripción de JAVA-001 registra `ollama run qwen3.5:4b`. El prompt ocupa las líneas 3–16 y el bloque Java final, las líneas 221–246. El informe registra su SHA-256 y distingue el código original, la propuesta y la corrección independiente. [Transcripción](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt) · [Índice de evidencias](../05-resultados/indice-evidencias.md)
- Los resultados de JS-001 se consultan en el informe de Node.js. Las capturas 8–10 muestran una respuesta parcial cuya sesión exacta sigue sin identificar. [Evidencia de JS-001](../05-resultados/JS-001-prueba-ollama.md)

## JAVA-001 — Compilación y ejecución nominal

Desde la raíz con PowerShell y un JDK. El registro usó OpenJDK Temurin `25.0.5.1+2` LTS y `javac 25.0.5.1`. La [fuente activa](../03-codigo-pruebas/Java/JavaHoraActual.java) usa `2026-11-24`; no usarla para reproducir el [original archivado](sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java) de `2026-11-20`, que corresponde también a la entrada de la sesión de solo código. Se copian el original y la [propuesta estructurada](sesiones/JAVA-001-QW-NEW-02-01/propuesta-qwen.java) como `JavaHoraActual.java` en directorios separados, sin editar sus bytes. La propuesta histórica de la captura 13 ya tiene el nombre correcto.

```powershell
[Console]::OutputEncoding = [Text.Encoding]::UTF8
$base = '03-codigo-pruebas/Java'
$sesion = '07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01'
$temp = Join-Path ([IO.Path]::GetTempPath()) ('JAVA-001-' + [guid]::NewGuid().ToString('N'))
$original = Join-Path $temp 'original'
$propuesta = Join-Path $temp 'propuesta'
$evaluador = Join-Path $temp 'evaluador'
$estructurada = Join-Path $temp 'propuesta-estructurada'
New-Item -ItemType Directory -Path $original, $propuesta, $evaluador, $estructurada | Out-Null
Copy-Item -LiteralPath (Join-Path $sesion 'codigo-original.java') -Destination (Join-Path $original 'JavaHoraActual.java')
Copy-Item -LiteralPath (Join-Path $sesion 'propuesta-qwen.java') -Destination (Join-Path $estructurada 'JavaHoraActual.java')

java -version
javac -version
javac -encoding UTF-8 -Xlint:all -d $original (Join-Path $original 'JavaHoraActual.java')
$compilacionOriginal = $LASTEXITCODE
"javac original: $compilacionOriginal"
if ($compilacionOriginal -eq 0) {
    java -cp $original JavaHoraActual
    "java original: $LASTEXITCODE"
}

javac -encoding UTF-8 -Xlint:all -d $propuesta "$base/JAVA-001-qwen-captura13/JavaHoraActual.java"
"javac propuesta histórica: $LASTEXITCODE"

javac -encoding UTF-8 -Xlint:all -d $estructurada (Join-Path $estructurada 'JavaHoraActual.java')
$compilacionEstructurada = $LASTEXITCODE
"javac propuesta estructurada: $compilacionEstructurada"
if ($compilacionEstructurada -eq 0) {
    java -cp $estructurada JavaHoraActual
    "java propuesta estructurada: $LASTEXITCODE"
}

javac -encoding UTF-8 -Xlint:all -d $evaluador "$base/JavaHoraActualEvaluadorOllama.java"
$compilacionEvaluador = $LASTEXITCODE
"javac evaluador: $compilacionEvaluador"
if ($compilacionEvaluador -eq 0) {
    java '-Dstdout.encoding=UTF-8' -cp $evaluador JavaHoraActualEvaluadorOllama
    "java evaluador: $LASTEXITCODE"
}
```

| Fuente | Resultado registrado que se espera reproducir |
|---|---|
| Original | `javac` devuelve `0` con una advertencia `[static]`. `java` devuelve `0` e imprime la descripción del formateador en lugar de una fecha formateada. |
| Propuesta histórica de Qwen (captura 13) | `javac` devuelve `1` con `cannot find symbol` para `fechaEspecifica`, declarada con tilde. |
| Propuesta estructurada de Qwen | `javac` y `java` devuelven `0`; `Fecha formateada: 20-11-2026`. |
| Corrección independiente de la sesión de solo código | `javac` y `java` devuelven `0`. Se imprime la fecha del sistema y la fecha fija `20-11-2026`. La primera depende del día de ejecución. |

[Diagnósticos históricos](../05-resultados/JAVA-001.md) · [Evaluación estructurada y prueba con fecha alternativa](sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md). Para reproducir esa segunda prueba, cambiar solo el literal en otra copia temporal, no en la propuesta archivada. La corrección del registro anterior se conserva en la revisión `2cc54a6` enlazada en el informe; el alias local `JavaHoraActualCorrecciones.java` contiene la propuesta histórica defectuosa, no esa corrección.

## JS-001 — Ejecución verificada con Node.js

Desde la raíz del repositorio, en PowerShell:

```powershell
$f = '03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_final.js'
node --version
$LASTEXITCODE
node --check $f
$LASTEXITCODE
node $f
$LASTEXITCODE
node --test --test-reporter=spec '07-reproducibilidad/JS-001-final.test.cjs'
$LASTEXITCODE
```

La ejecución documentada usó Node.js `v26.13.1`. Las cuatro invocaciones terminaron con código de salida `0`. El ejemplo imprimió el objeto de Carlos con edad `20`. La suite obtuvo **16 pruebas aprobadas y 0 fallidas** y se volvió a verificar en la auditoría estructural. [Suite](JS-001-final.test.cjs) · [Comandos y salidas observadas](../05-resultados/JS-001-prueba-ollama.md)

La [captura 11](<../02-entorno/evidencias/Pantallazo 11.png>) corrobora la ejecución de la versión final del evaluador. El informe también conserva la sonda ejecutada sobre la variante local `_modificado.js`, cuyo código coincide visualmente con el bloque de la captura 10. La sonda verificó la aceptación de `Infinity` y los retornos mixtos. [Hallazgos y procedencia](../05-resultados/JS-001-fallos-qwen.md)

## Ejecutar la suite del evaluador con npm

Desde la raíz, `npm test` ejecuta `node --test --test-reporter=spec 07-reproducibilidad/JS-001-final.test.cjs`. No requiere `npm install`: la suite usa módulos integrados de Node.js y la variante independiente `JS-001 __ Registro de usuarios_final.js`. No mide el desempeño de Qwen ni reproduce una inferencia. El comando directo anterior sigue disponible sin npm.

## Casos pendientes

- **JAVA-001, registro anterior.** Recuperar el prompt y la respuesta, y confirmar la correspondencia con `horaActual.java`. El bloque literal histórico y la rama de fecha inválida siguen sin ejecutar. [Informe JAVA-001](../05-resultados/JAVA-001.md)
- **JAVA-002.** Identificar primero el caso y sus artefactos. [Informe JAVA-002](../05-resultados/JAVA-002.md)
- **JS-001, sesión con el modelo.** Recuperar el prompt literal, la respuesta íntegra, la identificación y los parámetros efectivos de la sesión. La sonda de la variante local cubre entradas concretas y la suite de 16 pruebas cubre la versión final del evaluador. [Índice de evidencias](../05-resultados/indice-evidencias.md)
