# Plan del paquete de entrega académica

## Objetivo y estructura

Preparar una entrega autorizada que permita rastrear las doce sesiones, cotejar las evaluaciones y repetir comprobaciones independientes sin lanzar nuevas inferencias. Se propone conservar las rutas relativas y los nombres exactos del árbol en una carpeta raíz independiente. El inventario del final es una lista de candidatos por ruta, previa a la selección y revisión de privacidad. La copia se elaborará desde el árbol auditado con una lista de inclusión aprobada.

| Ruta | Función |
| --- | --- |
| Raíz | README, atributos de texto y scripts de la suite local. |
| 01-modelo y 02-entorno | Identificación del modelo y evidencia del entorno. |
| 03-codigo-pruebas y 04-prompts | Fuentes, catálogo y prompts con su procedencia. |
| 05-resultados y 06-analisis | Evaluaciones, trazabilidad, CSV y análisis comparativo. |
| 07-reproducibilidad | Guía, ejecutores, arneses, sesiones, manifiestos y documentos de auditoría. |
| Anexo de acceso controlado, si se autoriza | Originales cuya entrega esté restringida, con índice, responsable y permisos separados. |

El inventario marca «Sin seguimiento» para rutas actualmente no versionadas. Entre las necesarias para la trazabilidad y reproducción figuran README, atributos Git, ejecutores, arneses, referencias sintéticas, carpetas de sesiones y preparación, informes, catálogo y ENM-001. Un archivo sin seguimiento se incorpora explícitamente por ruta y huella cuando se apruebe su entrega. La marca «Rastreado» describe el índice de Git; la fuente del paquete son los bytes verificados del árbol actual.

## Nota de portabilidad de QW-NEW-06

Se corrigieron tres enlaces en documentos sin protección directa: uno en [prompts-codex.md](../04-prompts/prompts-codex.md) y dos en [JS-003.md](../05-resultados/JS-003.md). El enlace de [errores.md](../04-prompts/errores.md) ya estaba corregido.

El [catálogo sellado de Qwen](../04-prompts/prompts-qwen.md) conserva un enlace cuyo segmento de sesión está en minúsculas. En un sistema sensible a mayúsculas puede fallar la navegación. La ruta correcta de consulta es [prompt.txt de QW-NEW-06](sesiones/JS-003-QW-NEW-06-01/prompt.txt); la [evaluación](sesiones/JS-003-QW-NEW-06-01/evaluacion.md) usa la misma carpeta. Esta nota complementa el catálogo y preserva sus bytes, los manifiestos y el archivo de destino. El defecto del enlace Markdown es independiente de la integridad del prompt y de la ejecución registrada.

## Dependencias y comandos

| Dependencia | Versión registrada y función |
| --- | --- |
| PowerShell | PowerShell 7 para los ejecutores sellados. La versión efectiva consta en los entornos de sesión. |
| Node.js | 26.13.1 en las comprobaciones de JS-001. La suite usa módulos integrados; puede lanzarse directamente sin instalar paquetes. |
| OpenJDK Temurin | 25.0.5.1+2 LTS, con javac 25.0.5.1, para la reproducción Java documentada. |
| Python y SQLite | 3.14.10 y 3.50.4 en la referencia histórica; 3.15.2 y 3.53.4 en las comprobaciones posteriores. Se usa la biblioteca estándar y bases sintéticas. |
| Ollama y modelo | 0.40.18 en A y 0.40.19 en B bajo ENM-001, con qwen3.5:4b Q4_K_M. La revisión de archivos y los comandos en seco no necesitan generar texto. |

Desde la raíz de la futura copia, con dependencias disponibles:

```powershell
pwsh -NoProfile -File './07-reproducibilidad/Invoke-JS001Comprension.ENM-001.ps1' -VerifyTemplates
node --test --test-reporter=spec './07-reproducibilidad/JS-001-final.test.cjs'
node --test './07-reproducibilidad/JS-003.test.cjs'
python -I -B './07-reproducibilidad/PY-001.test.py' -v
```

La [guía de reproducción](<paso a paso.md>) detalla Java y los resultados esperados, incluidos los fallos históricos. Compilar las capturas Java en directorios separados y con el nombre de su clase pública según la guía. Los comandos archivados con rutas absolutas se conservan como evidencia; en la copia se resuelven los intérpretes y temporales del equipo receptor. Consultar también el [informe comparativo](../06-analisis/resultados-comparativos.md) y [ENM-001](enmiendas/ENM-001-cambio-entorno-ollama.md). Quedan fuera de este plan la ejecución de Run, SonarQube y las cargas archivadas.

## Manifiestos y validación independiente

**Nota de cierre de la validación aislada.** Se conserva la base histórica de 22 archivos. La composición ensayada de 31 añade exclusivamente nueve `prompt.txt` y permitió verificar doce plantillas con el ejecutor sellado actual. La reproducción integral de sesiones requiere artefactos adicionales. La segunda fecha nominal de QW-NEW-02 sigue sin acreditarse en aislamiento. [Inventario y resultados](validacion-nucleo-reproducible.md)

1. En la custodia original, leer cada uno de los 30 manifiestos como UTF-8, resolver cada ruta desde el directorio de su manifiesto, comprobar que queda dentro de la raíz y cotejar su SHA-256 con los bytes del archivo. Registrar 266 verificaciones y cualquier error. Comprobar también que las rutas coincidan en mayúsculas componente por componente.
2. En una carpeta independiente sin base Git, copiar por lista autorizada, preservar nombres y bytes y generar un manifiesto de distribución separado con solo los archivos entregados. Para cada derivado, registrar las huellas del original y del derivado, procedencia, finalidad y modificación autorizada. Conservar los manifiestos históricos como registros de custodia y documentar qué entradas requieren el anexo.
3. Verificar el manifiesto de distribución desde la copia independiente; contrastar las entradas históricas entregadas y enumerar explícitamente toda entrada ausente por exclusión. Ejecutar únicamente los arneses permitidos y la comprobación seca, registrar comandos, versiones, salida y código de retorno, y verificar navegación desde la raíz sin dependencia de unidades locales. La revisión ENM-001 reconstruye las doce plantillas y coteja nueve capturas directamente; cotejar también las otras tres desde el catálogo, los originales y las solicitudes archivadas.
4. Comprobar que las inclusiones son legibles, que las referencias a anexos informan qué se restringió y que las brechas históricas no se presentan como evidencias recuperadas.

## Exclusiones, acceso y efecto

- **Pantallazo 14:** excluir. Muestra contexto de terminal y texto introducido en el chat interactivo; su exclusión no impide verificar QW-NEW-01 por su captura estructurada. El resto de las imágenes se trata según la [auditoría de privacidad](auditoria-privacidad-distribucion.md).
- **Respuestas de QW-NEW-10 y QW-NEW-12:** restringir sus cuatro originales JSON y Markdown. Sin el anexo, esos bytes no estarán disponibles para cotejo íntegro. Los dos manifiestos de captura conservan sus entradas y deben informar cuatro destinos deliberadamente ausentes en esa edición. Siguen disponibles las evaluaciones revisadas, las métricas derivadas y arneses independientes. La restricción no impide ejecutar las suites de referencia ni reconstruir los prompts. Ningún derivado sustituye la huella del original.
- **Datos de equipo y permisos:** las transcripciones, modelos, logs y metadatos se revisan antes de aprobar su inclusión. Cuando se autorice una copia derivada, preservar los datos técnicos pertinentes y documentar cualquier reducción de verificabilidad. También se revisan licencias, correos de ejemplo y derechos de distribución.
- **Excluir por defecto:** base Git, credenciales, perfiles locales, cachés, binarios de herramientas, dependencias instaladas, archivos temporales, salidas de compilación no seleccionadas y artefactos fuera del inventario. Su ausencia evita arrastrar estado de máquina. Instalar dependencias en el receptor es una actividad separada de la verificación del paquete.

Una **entrega académica privada** puede incluir un anexo restringido para evaluadores autorizados, con permisos explícitos. Una **publicación pública** exige revisión adicional de privacidad y licencias, selección de derivados y autorización específica. El inventario no aprueba ninguna de esas distribuciones.

## Lista de verificación académica

Los estados respetan la [matriz académica](cumplimiento-issue-27.md). OA-01 es una observación adicional pendiente de cotejo.

| ID | Estado vigente | Verificable con el material actual | Dependencia restante |
| --- | --- | --- | --- |
| R01 | Parcialmente cumplido | Los doce prompts nuevos y sus solicitudes. | Prompts históricos literales y fuente del evaluador. |
| R02 | Parcialmente cumplido | Trazabilidad y autoría documentada de las sesiones nuevas. | Mapa de expedientes históricos, artefactos y autorías faltantes. |
| R03 | No verificable | Ausencia de un vínculo acreditado para EXP-001 a EXP-003. | Asignación explícita y comandos y salidas originales. |
| R04 | Parcialmente cumplido | Rutas actuales y nota portable de QW-NEW-06. | Lista académica exacta y rutas históricas pendientes. |
| R05 | Parcialmente cumplido | Modelo efectivo, grupos de Ollama y ENM-001. | Metadatos históricos y alcance de la comparación solicitada. |
| R06 | Parcialmente cumplido | Fallos registrados, incluida la propuesta Java histórica y la suite PY-001. | Lista de las tres correcciones y evidencia académica original. |
| R07 | Cumplido en el corpus local | Registro de pruebas ejecutadas, fallidas, propuestas y pendientes. | Cotejar la cobertura con el alcance académico original. |
| R08 | Pendiente | Guía, arneses y manifiestos disponibles; plan de entrega creado. | Autorización, selección privada o pública y validación del paquete independiente. |
| OA-01 | Pendiente de cotejo académico | Avance documental con exportaciones, reglas observadas y discrepancias. [Resultados de Lukas](../06-analisis/resultados-sonarqube-lukas.md) | Fuente del evaluador, código exacto y vínculo con la revisión y configuración efectiva de la corrida. |

## Criterios de aceptación

- Autorización del alcance y de los destinatarios. Exclusiones y acceso al anexo documentados.
- Inventario final por ruta exacta, clasificación y SHA-256. Incorporación explícita de los archivos necesarios sin seguimiento.
- Integridad del corpus original confirmada y manifiesto del paquete verificado en directorio independiente. Las diferencias previstas por restricción tienen registro explícito.
- Pruebas independientes y comprobaciones en seco con resultados esperados, incluidas las limitaciones de Java y los datos sintéticos. Registro de fallos esperados y de cualquier desviación.
- Documentación navegable, 12 sesiones y 18 registros preservados en la custodia, estados académicos intactos y reporte de brechas pendientes. La aceptación del paquete es distinta de la aprobación académica.

## Inventario explícito de candidatos

«Candidato» presupone revisión final de dependencias y pertinencia. «Revisión» y «Revisión de rutas» requieren aprobación del contenido exacto. «Derivado» propone anonimización posterior. «Restringido» identifica el anexo controlado. «Excluir» conserva el original fuera del paquete. La lista se cerrará al autorizar la entrega; ninguna fila acredita que el archivo ya fue empaquetado.

| Ruta desde la raíz | Estado en Git | Distribución propuesta |
| --- | --- | --- |
| `.gitattributes` | Sin seguimiento | Candidato |
| `.gitignore` | Rastreado | Candidato |
| `01-modelo/seleccion-modelo.md` | Rastreado | Candidato |
| `02-entorno/configuracion.md` | Rastreado | Revisión |
| `02-entorno/evidencias/Pantallazo 1.png` | Sin seguimiento | Derivado |
| `02-entorno/evidencias/Pantallazo 10.png` | Sin seguimiento | Revisión |
| `02-entorno/evidencias/Pantallazo 11.png` | Sin seguimiento | Derivado |
| `02-entorno/evidencias/Pantallazo 12.png` | Sin seguimiento | Derivado |
| `02-entorno/evidencias/Pantallazo 13.png` | Sin seguimiento | Derivado |
| `02-entorno/evidencias/Pantallazo 14.png` | Sin seguimiento | Excluir |
| `02-entorno/evidencias/Pantallazo 2.png` | Sin seguimiento | Candidato |
| `02-entorno/evidencias/Pantallazo 3.png` | Sin seguimiento | Derivado |
| `02-entorno/evidencias/Pantallazo 4.png` | Sin seguimiento | Derivado |
| `02-entorno/evidencias/Pantallazo 5.png` | Sin seguimiento | Derivado |
| `02-entorno/evidencias/Pantallazo 6.png` | Sin seguimiento | Candidato |
| `02-entorno/evidencias/Pantallazo 7.png` | Sin seguimiento | Derivado |
| `02-entorno/evidencias/Pantallazo 8.png` | Sin seguimiento | Revisión |
| `02-entorno/evidencias/Pantallazo 9.png` | Sin seguimiento | Candidato |
| `02-entorno/instalacion.md` | Rastreado | Revisión |
| `03-codigo-pruebas/catalogo-nomenclatura.md` | Sin seguimiento | Candidato |
| `03-codigo-pruebas/inventario-pruebas.md` | Rastreado | Candidato |
| `03-codigo-pruebas/Java/GeneradorReporte.java` | Rastreado | Revisión |
| `03-codigo-pruebas/Java/JAVA-001-qwen-captura13/JavaHoraActual.java` | Sin seguimiento | Revisión |
| `03-codigo-pruebas/Java/JavaHoraActual.java` | Rastreado | Revisión |
| `03-codigo-pruebas/Java/JavaHoraActualCorrecciones.java` | Rastreado | Revisión |
| `03-codigo-pruebas/Java/JavaHoraActualEvaluadorOllama.java` | Sin seguimiento | Revisión |
| `03-codigo-pruebas/Java/JavaHoraActualFinal.java` | Sin seguimiento | Revisión |
| `03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_final.js` | Sin seguimiento | Revisión |
| `03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_modificado.js` | Rastreado | Revisión |
| `03-codigo-pruebas/javascript/JS-001 — Registro de usuarios.js` | Rastreado | Revisión |
| `03-codigo-pruebas/javascript/JS-003-codigo-pruebas.js` | Rastreado | Revisión |
| `03-codigo-pruebas/Python/03-codigo-prueba-corregido.py` | Rastreado | Revisión |
| `03-codigo-pruebas/Python/03-codigo-prueba.py` | Rastreado | Revisión |
| `04-prompts/comprension.md` | Rastreado | Candidato |
| `04-prompts/errores.md` | Rastreado | Candidato |
| `04-prompts/optimizacion.md` | Rastreado | Candidato |
| `04-prompts/prompts-codex.md` | Sin seguimiento | Candidato |
| `04-prompts/prompts-qwen.md` | Sin seguimiento | Candidato |
| `04-prompts/seguridad.md` | Rastreado | Candidato |
| `05-resultados/evaluaciones.csv` | Rastreado | Candidato |
| `05-resultados/indice-evidencias.md` | Sin seguimiento | Candidato |
| `05-resultados/JAVA-001.md` | Rastreado | Candidato |
| `05-resultados/JAVA-002.md` | Rastreado | Candidato |
| `05-resultados/JS-001-fallos-qwen.md` | Sin seguimiento | Candidato |
| `05-resultados/JS-001-prueba-ollama.md` | Sin seguimiento | Candidato |
| `05-resultados/JS-001.md` | Rastreado | Candidato |
| `05-resultados/JS-003.md` | Sin seguimiento | Candidato |
| `05-resultados/matriz-trazabilidad.md` | Sin seguimiento | Candidato |
| `05-resultados/PY-001.md` | Sin seguimiento | Candidato |
| `05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt` | Sin seguimiento | Revisión de rutas |
| `06-analisis/conclusiones.md` | Rastreado | Candidato |
| `06-analisis/evaluacion.md` | Rastreado | Candidato |
| `06-analisis/limitaciones.md` | Rastreado | Candidato |
| `06-analisis/relacion-llm-sonarqube.md` | Sin seguimiento | Candidato |
| `06-analisis/resultados-comparativos.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/auditoria-privacidad-distribucion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/cumplimiento-issue-27.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/enmiendas/ENM-001-cambio-entorno-ollama.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/Invoke-JS001Comprension.ENM-001.ps1` | Sin seguimiento | Candidato |
| `07-reproducibilidad/Invoke-JS001Comprension.ps1` | Sin seguimiento | Candidato |
| `07-reproducibilidad/JS-001-final.test.cjs` | Sin seguimiento | Revisión |
| `07-reproducibilidad/JS-003.test.cjs` | Sin seguimiento | Revisión |
| `07-reproducibilidad/paso a paso.md` | Rastreado | Candidato |
| `07-reproducibilidad/plan-paquete-entrega.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/codigo-original.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/comprobar-equivalencia.cjs` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/manifiesto-preliminar-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/README.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-04-01/plan-evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/manifiesto-referencia-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/pruebas.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/pruebas.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/sintaxis.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/sintaxis.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/version.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/version.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-JS-003/plan-evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/preparacion-PY-001/contrato-sintetico.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/entorno-python.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/entorno-python.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/plantillas.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/plantillas.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/pruebas.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/pruebas.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-PY-001/manifiesto-preparacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/preparacion-PY-001/plan-evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/preparacion-PY-001/referencia_evaluador.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/PY-001.test.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/recuperacion-entorno-python/comandos.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/recuperacion-entorno-python/comparacion-entornos.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/recuperacion-entorno-python/entorno-actual.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/recuperacion-entorno-python/entorno-anterior.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/recuperacion-entorno-python/manifiesto-recuperacion-sha256.txt` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/recuperacion-entorno-python/pruebas.stderr.txt` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/recuperacion-entorno-python/pruebas.stdout.txt` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/control-parse.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/control-parse.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/integridad.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/java-version.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/java-version.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/javac-version.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/javac-version.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/original-java.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/original-java.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/original-javac.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/original-javac.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-1-java.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-1-java.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-1-javac.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-1-javac.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-2-java.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-2-java.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-2-javac.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-2-javac.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/propuesta-qwen.java` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/codigo-original.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/codigo-original.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/comportamiento.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/comportamiento.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/sintaxis.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/sintaxis.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/version.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/version.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/codigo-original.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/complementarias.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/complementarias.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/comprobar-entradas.cjs` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/previstas.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/previstas.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/sintaxis.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/sintaxis.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/version.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/version.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/codigo-original.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/codigo-original.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/JS-003-propuesta-qwen.test.cjs` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/node.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/node.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/propuesta.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/propuesta.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/referencia.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/referencia.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/propuesta-qwen.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/codigo-original.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/bloque-qwen.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/diferencias-modelo.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pagado.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pagado.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pagado.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pendiente.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pendiente.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pendiente.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/equivalencia.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/equivalencia.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/JS-003-equivalencia.test.cjs` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/node.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/node.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/referencia.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/referencia.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/codigo-original.js` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/cuerpos-json.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/cuerpos-json.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/JS-003-cuerpos-json.test.cjs` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/node.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/node.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/referencia.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/referencia.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/codigo-original.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/comprobar_sqlite.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/entorno.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/entorno.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/manifiesto-verificacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/referencia.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/referencia.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/sqlite.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/sqlite.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/verificacion-independiente.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/codigo-original.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/comprobar-solucion.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/extraccion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/metricas.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/referencia.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/referencia.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/solucion-qwen.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/solucion.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/solucion.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/suite-qwen.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/suite.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/suite.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/respuesta.json` | Sin seguimiento | Restringido |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/respuesta.md` | Sin seguimiento | Restringido |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/codigo-original.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/comprobar-contexto.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/comprobar-propuesta.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/contexto.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/contexto.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/extraccion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/metricas.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/propuesta-qwen.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/propuesta.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/propuesta.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/referencia.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/referencia.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/respuesta.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/respuesta.md` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/codigo-original.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/ejecucion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/entorno.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evaluacion.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/comandos.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/comprobar-sqlite.py` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/contexto.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/contexto.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/extraccion.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/fragmento-defensivo-1.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/fragmento-defensivo-2.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/metricas.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/referencia.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/referencia.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/sqlite.stderr.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/sqlite.stdout.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/manifiesto-evaluacion-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/manifiesto-sha256.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/prompt.txt` | Sin seguimiento | Revisión |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/respuesta.json` | Sin seguimiento | Restringido |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/respuesta.md` | Sin seguimiento | Restringido |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/solicitud.json` | Sin seguimiento | Revisión |
| `07-reproducibilidad/transicion-ollama-04019/comandos.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/transicion-ollama-04019/comparacion-entornos.md` | Sin seguimiento | Candidato |
| `07-reproducibilidad/transicion-ollama-04019/diferencias-modelo.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/transicion-ollama-04019/entorno-actual.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/transicion-ollama-04019/entorno-anterior.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/transicion-ollama-04019/manifiesto-transicion-sha256.txt` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/transicion-ollama-04019/modelo-actual.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/transicion-ollama-04019/modelo-anterior.json` | Sin seguimiento | Revisión de rutas |
| `07-reproducibilidad/transicion-ollama-04019/revision-ejecutor.diff` | Sin seguimiento | Candidato |
| `07-reproducibilidad/transicion-ollama-04019/verificacion-plantillas.stdout.txt` | Sin seguimiento | Revisión de rutas |
| `package-lock.json` | Rastreado | Revisión |
| `package.json` | Rastreado | Revisión |
| `README.md` | Sin seguimiento | Candidato |

## Materiales recibidos de Lukas

Los archivos de la tabla amplían el inventario de custodia. Su inclusión en una futura copia académica queda sujeta a autorización explícita de destinatarios y alcance, revisión de privacidad y comprobación de derechos. [Revisión de privacidad](auditoria-privacidad-distribucion.md#evidencias-recibidas-de-lukas)

| Ruta desde la raíz | Estado en Git | Distribución propuesta |
| --- | --- | --- |
| `evidencia_t_cnica_y_reproducibilidad_sonarqube_cloud.md` | Sin seguimiento | Custodia local, pendiente de revisión y autorización |
| `reportes_sonarqube.zip` | Sin seguimiento | Custodia local, pendiente de revisión y autorización |
| `reportes_sonarqube/reportes_sonarqube/1.sonar-project.properties` | Sin seguimiento | Custodia local, pendiente de revisión y autorización |
| `reportes_sonarqube/reportes_sonarqube/2.generar_reporte.py` | Sin seguimiento | Custodia local, pendiente de revisión y autorización |
| `reportes_sonarqube/reportes_sonarqube/3.reporte_sonar_fastapi.csv` | Sin seguimiento | Custodia local, pendiente de revisión y autorización |
| `reportes_sonarqube/reportes_sonarqube/4.metricas_originales.json` | Sin seguimiento | Custodia local, pendiente de revisión y autorización |
| `reportes_sonarqube/reportes_sonarqube/5.incidencias_originales.json` | Sin seguimiento | Custodia local, pendiente de revisión y autorización |
| `reportes_sonarqube/reportes_sonarqube/6.duplicaciones_originales.json` | Sin seguimiento | Custodia local, pendiente de revisión y autorización |
| `06-analisis/resultados-sonarqube-lukas.md` | Sin seguimiento | Candidato sujeto a revisión de identificadores y enlaces |
| `07-reproducibilidad/manifiesto-sonarqube-originales-sha256.txt` | Sin seguimiento | Referencia de custodia, sujeta a revisión de rutas e inclusión |
| `07-reproducibilidad/manifiesto-sonarqube-documentacion-sha256.txt` | Sin seguimiento | Referencia de custodia para la documentación integrada |

La selección futura debe registrar qué destinos de enlaces y manifiestos quedan fuera de la copia autorizada. Las seis entradas del ZIP duplican los seis archivos sueltos, por lo que cualquier propuesta de distribución debe justificar qué copias incluye.

## Huellas documentales de este cierre

Separadas de las 266 comprobaciones experimentales. Las 14 imágenes conservan las huellas observadas antes de la intervención. Pantallazo 14 también coincide con la huella E14 previamente documentada.

| Documento | SHA-256 anterior | SHA-256 posterior |
| --- | --- | --- |
| `04-prompts/prompts-codex.md` | `0492452c12c8d602e3697f47a747f21443692938f426dcc3065910902d200bad` | `382e311ce8fe259b9cf7b1e32cc2f1baf04016a88fa5968f0bdf2a78893c7441` |
| `05-resultados/JS-003.md` | `5c1ce18b69dd44d3d516bb9ba109934669712cea06228c83325588df41018c9d` | `98a0e39b05e5191210ee3616e0ab4b9110ee58e76d4083c32aac8eedd85ca854` |
