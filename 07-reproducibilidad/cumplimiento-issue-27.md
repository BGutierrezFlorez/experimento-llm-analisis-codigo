# Auditoría de cumplimiento académico · Issue #27

## Base de la auditoría

La fuente académica original (Word del evaluador o exportación del hilo con sus adjuntos) no se localizó en el repositorio, el adjunto disponible ni el historial local alcanzable. El README, la matriz y el registro de encargos de asistentes contienen referencias secundarias. Los ocho requisitos de esta matriz se toman de la **transcripción de trabajo facilitada en el encargo, pendiente de cotejo**. Se evaluó el respaldo técnico local. La aprobación académica sigue pendiente.

Se inspeccionaron la documentación, las capturas identificadas por los informes históricos, las respuestas archivadas, las evaluaciones y los registros accesibles de Git. La búsqueda de EXP y del Issue incluyó cambios históricos locales mediante `git log --all`. El Pantallazo 14 se revisó visualmente. El alcance fue local; no se consultaron servicios externos. La ausencia de un documento en este alcance deja abierta su recuperación.

**Estado comprobado:** 12 sesiones ejecutadas y evaluadas, 12 prompts archivados cotejados byte a byte con sus solicitudes, 18 filas CSV (6 históricas y 12 experimentales), 266 entradas SHA-256 de 30 manifiestos, 47 archivos catalogados (34 directamente protegidos), 158 enlaces de catálogo e integración verificados, consolidación comparativa presente e índice de Git vacío.

## Matriz de cumplimiento

La fuente académica de **R01–R08** es la transcripción de trabajo del encargo. En cada fila, los códigos E remiten a rutas y huellas comprobadas en el registro posterior.

| ID y requisito | Estado técnico | Evidencia, autoría y sesiones | Verificación independiente y límites | Brecha y acción necesaria |
| --- | --- | --- | --- | --- |
| R01 · Completar los cuatro archivos de prompts con las instrucciones realmente utilizadas | Parcialmente cumplido | E1–E2. QW-NEW-01 a 12 tienen entradas archivadas; el catálogo identifica la procedencia de los registros históricos y separa los encargos del evaluador. | Se cotejaron las 12 solicitudes. La entrada recuperada de Java es solo código; los resúmenes y extractos de asistentes no acreditan instrucciones históricas completas. | Solicitar prompts literales históricos, con fecha, sesión y exportación que acredite su envío. Cotejar además los enlaces de categoría. |
| R02 · Relacionar cada experimento con original, código corregido, modelo y respuesta original | Parcialmente cumplido | E3–E5, E8–E10. Las 12 sesiones nuevas enlazan capturas y evaluaciones. Se distinguen originales, propuestas de Qwen y referencias del evaluador. | Se cotejaron respuestas JSON y Markdown, inventario de sesiones y manifiestos. Comprensión y seguridad pueden carecer de una corrección completa. Faltan atribuciones históricas. | Solicitar el mapa original de experimentos y sus artefactos. Identificar para cada caso si hubo propuesta, corrección del evaluador o ninguna variante. |
| R03 · Entregar comandos y resultados de EXP-001, EXP-002 y EXP-003 | No verificable | E3–E4. Los tres IDs figuran como pendientes. Los comandos existentes corresponden a sesiones identificadas o a verificaciones del evaluador, sin vínculo acreditado a esos IDs. | La búsqueda local no aportó un nexo documental para ninguno de los tres. | Pedir al autor el documento que asignó los IDs y los comandos y resultados originales de cada uno, con salidas, entorno y procedencia. |
| R04 · Corregir rutas faltantes | Parcialmente cumplido | E3, E5 y E12. Inventario, catálogo y consolidación enlazan las rutas disponibles. La ruta restaurada de la propuesta Java tiene procedencia documentada. | Se comprobaron 158 vínculos del catálogo y su integración. Hay una ruta de categoría con capitalización distinta en Windows y siguen pendientes rutas históricas. | Cotejar la lista exacta del evaluador. Corregir la capitalización y resolver identidades en una intervención posterior autorizada. |
| R05 · Aclarar diferencias entre modelos | Parcialmente cumplido | E1, E6–E7 y E15. QW-NEW-01 a 09 pertenecen al grupo A y QW-NEW-10 a 12 al B. Los JSON identifican el modelo y el motor de las sesiones nuevas. | ENM-001 y la transición acreditan continuidad de digest y parámetros solicitados. Java histórico es parcialmente atribuible; JS-001 histórico no tiene identidad confirmada. | Solicitar identificación y metadatos de los modelos históricos que el evaluador quería comparar. Mantener separados modelo, cuantización y versión del motor. |
| R06 · Documentar las correcciones que fallaron | Parcialmente cumplido | E8–E10. La propuesta Java de solo código falló; la estructurada QW-NEW-02 pasó las pruebas nominales. QW-NEW-10 entregó una suite con una aserción fallida. | La compilación histórica y la evaluación sellada distinguen el fallo de Qwen de la corrección independiente. El fallo de la suite se conserva con traceback y código de salida. | Obtener la lista académica de las tres correcciones solicitadas y cotejarla con los fallos documentados y las respuestas faltantes. |
| R07 · Identificar pruebas no ejecutadas o sin evidencia recuperable | Cumplido | E3, E9–E12. Los informes distinguen pruebas archivadas, fallidas, no ejecutadas y evidencias pendientes. Los arneses independientes se atribuyen al evaluador. | Se verificó la existencia de registros de compilación, salidas y evaluaciones seleccionadas. La clasificación describe el corpus local disponible. | Cotejar con el alcance académico original e incorporar las evidencias históricas si se recuperan. |
| R08 · Preparar un paquete experimental reproducible | Pendiente | E11–E13 y [guía local](<paso a paso.md>). Existen comandos, arneses, capturas, ejecutores y manifiestos del trabajo técnico. | Las 266 huellas coinciden. Esta revisión documental no valida un paquete exportado ni prueba una instalación limpia. | Obtener autorización, cerrar privacidad y alcance, definir contenido y comprobar un paquete en un entorno separado antes de entregarlo. |

## Prompt histórico, reconstrucción y sesiones nuevas

| Documento | Resultado del cotejo |
| --- | --- |
| [Comprensión](../04-prompts/comprension.md) | El registro anterior de JAVA-001 es un resumen temático. Las instrucciones de comprensión nuevas tienen capturas independientes. |
| [Errores](../04-prompts/errores.md) | Distingue el resumen anterior de JAVA-001 de los literales nuevos. La ruta de QW-NEW-06 usa minúsculas en el segmento de sesión; la carpeta real usa mayúsculas. Puede fallar en un sistema sensible a mayúsculas. |
| [Optimización](../04-prompts/optimizacion.md) | La refactorización histórica aparece como resumen. La transcripción de solo código no acredita una consigna histórica de optimización. Las plantillas experimentales corresponden a sesiones nuevas. |
| [Seguridad](../04-prompts/seguridad.md) | La respuesta histórica parcial de JS-001 no permite reconstruir la instrucción literal. Los prompts nuevos se sustentan en su propio registro de solicitud. |
| [Catálogo Qwen](../04-prompts/prompts-qwen.md) | QW-JAVA-01 recupera el bloque de entrada de solo código desde la transcripción, retirando marcadores de terminal según su procedencia. QW-JAVA-02 es un resumen y la entrada QW-JS-01 sigue sin localizarse. Las reconstrucciones de plantilla con código archivado corresponden a QW-NEW, separadas de los registros históricos. |
| [Registro Codex](../04-prompts/prompts-codex.md) | Encargos de desarrollo y evaluación con extractos y resúmenes. Su presencia no acredita que todos se enviaran a Codex. |
| [Inventario comparativo](../06-analisis/resultados-comparativos.md) | Los 12 prompts de las sesiones nuevas coinciden con el campo prompt de la solicitud. |

## EXP-001, EXP-002 y EXP-003

| ID | Identidad local | Documento que debe facilitar el autor |
| --- | --- | --- |
| EXP-001 | Caso, modelo, prompt, respuesta y ejecución sin vínculo probatorio. | Word o hilo original donde se definió EXP-001, más evidencia de la sesión que lo mencione explícitamente. |
| EXP-002 | Caso, modelo, prompt, respuesta y ejecución sin vínculo probatorio. | Word o hilo original donde se definió EXP-002, más evidencia de la sesión que lo mencione explícitamente. |
| EXP-003 | Caso, modelo, prompt, respuesta y ejecución sin vínculo probatorio. | Word o hilo original donde se definió EXP-003, más evidencia de la sesión que lo mencione explícitamente. |

Para cada ID hacen falta ruta y revisión del original y de la corrección, autoría de cada variante, etiqueta y configuración del modelo, prompt enviado, respuesta íntegra, comandos, salidas, códigos de retorno, fecha y entorno. Si la prueba nunca se ejecutó, solicitar constancia explícita de ese estado. Las coincidencias temáticas con los cuatro casos nuevos no permiten atribución.

## Nomenclatura, autoría y calidad de las pruebas

- La fuente activa `JavaHoraActual.java` usa una fecha distinta del original de QW-NEW-02. La identidad de `horaActual.java` sigue pendiente. Los archivos locales `JavaHoraActualFinal.java` y `JavaHoraActualCorrecciones.java` son copias byte a byte de la propuesta fallida de solo código. La revisión `2cc54a6` del nombre homónimo es una corrección del evaluador. `JavaHoraActualEvaluadorOllama.java` es otra intervención independiente. La propuesta estructurada QW-NEW-02 sí compiló bajo el nombre de su clase y pasó dos casos. [Informe JAVA-001](../05-resultados/JAVA-001.md)
- `GeneradorReporte.java` carece de atribución experimental confirmada. El informe [JAVA-002](../05-resultados/JAVA-002.md) y el [marcador Python](../03-codigo-pruebas/Python/03-codigo-prueba-corregido.py) están vacíos. El [catálogo](../03-codigo-pruebas/catalogo-nomenclatura.md) distingue los aliases, las fuentes, las variantes y sus huellas.
- **Ejecutadas con respaldo:** las 16 pruebas de JS-001 cubren la versión del evaluador; las nueve de PY-001 cubren original y referencia. Las comprobaciones de la propuesta de Qwen se documentan por separado. [JS-001](../05-resultados/JS-001-prueba-ollama.md) · [PY-001](sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/referencia.stderr.txt)
- **Fallidas o sin alcanzar:** la propuesta de solo código Java falló en compilación. En la suite literal que Qwen propuso para QW-NEW-10 pasaron los primeros dos casos, el tercero falló por una expectativa contradictoria y el cuarto quedó sin alcanzar. Esa suite consultaba SQLite directamente y no invocaba la función propuesta. [Evaluación](sesiones/PY-001-QW-NEW-10-01/evaluacion.md)
- **No ejecutadas o sin respaldo recuperable:** el bloque de referencia histórica Java y la rama de fecha inválida siguen sin ejecutar según el informe. Las imágenes parciales de JS-001 dejan sin recuperar el prompt, la respuesta íntegra y la identidad de sesión. JAVA-002 sigue sin evidencia. [Índice](../05-resultados/indice-evidencias.md) · [Limitaciones](../06-analisis/limitaciones.md)

## Modelos y entornos acreditados

En JAVA-001 anterior se reportaron Qwen 3.5 4B y Ollama 0.40.16. La transcripción posterior de solo código acredita el comando con el modelo `qwen3.5:4b`, con parámetros efectivos no recuperados. La etiqueta histórica de JS-001 se reportó sin confirmación de sesión. No hay base suficiente para atribuir diferencias entre modelos a partir de esos materiales. [Ficha del modelo](../01-modelo/seleccion-modelo.md) · [Transcripción Java](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt)

Las sesiones estructuradas registran `qwen3.5:4b`, Q4_K_M y digest `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`. La solicitud conserva `stream=false`, `think=false`, semilla 27, temperatura 0, top_k 20, top_p 0.95, num_ctx 8192 y num_predict 3072. El grupo A usó Ollama 0.40.18 y el B 0.40.19. La evaluación pasó de Python 3.14.10 y SQLite 3.50.4 a Python 3.15.2 y SQLite 3.53.4; la ubicación del repositorio pasó de D: a E:. Son variaciones registradas de motor y entorno. El diseño no permite atribución causal de diferencias de calidad o rendimiento. [ENM-001](enmiendas/ENM-001-cambio-entorno-ollama.md) · [Recuperación del entorno](recuperacion-entorno-python/comparacion-entornos.md)

## Revisión preliminar de privacidad y alcance

| Ubicación | Observación y tratamiento previo al paquete |
| --- | --- |
| [Pantallazo 14](<../02-entorno/evidencias/Pantallazo 14.png>) | La ventana identifica una consola elevada, directorio del sistema y contexto de terminal. Muestra un comando pegado en el chat interactivo de Ollama y texto del modelo; no acredita ejecución del script por PowerShell. En la revisión visual no vi una credencial evidente. Revisar el fondo y el contexto visible, y decidir si la captura aporta valor. Si se incluye, crear una copia de difusión revisada y conservar el original intacto. La evidencia de ejecución de QW-NEW-01 está en su captura estructurada. |
| [Capturas de entorno](../02-entorno/evidencias/) y [transcripción Java](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt) | Revisar manualmente terminal, ventanas de fondo, nombres de cuenta, rutas, datos de terceros y cualquier secreto visible. Las capturas 8–11 y 13 tienen valor histórico específico. El cribado preliminar no certifica el conjunto para publicación. |
| [Registros de comandos de PY-001](sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/comandos.json), [transición](transicion-ollama-04019/) y [recuperación de Python](recuperacion-entorno-python/) | Los registros contienen rutas absolutas de equipo, identificadores del perfil local y datos de entorno. Determinar qué campos necesita el evaluador; preparar derivados con rutas generalizadas si se autorizan. Verificar credenciales y datos de terceros mediante revisión autorizada del contenido a distribuir. |
| [Evaluación QW-NEW-12](sesiones/PY-001-QW-NEW-12-01/evaluacion.md) y [evaluación QW-NEW-10](sesiones/PY-001-QW-NEW-10-01/evaluacion.md) | Revisar las respuestas originales JSON y Markdown y los derivados asociados antes de distribuirlos. QW-NEW-12 incumplió el alcance defensivo; el informe sellado señala las líneas correspondientes. La respuesta de QW-NEW-10 también contiene un ejemplo de ataque. Mantener las capturas selladas y decidir acceso y tratamiento de derivados con el autor. |

## Registro de rutas y huellas

Las huellas siguientes identifican los archivos observados. Para documentos no sellados son huellas de auditoría, independientes de las 266 comprobaciones históricas.

| Evidencia | Ruta relativa al informe | SHA-256 | Protección directa |
| --- | --- | --- | --- |
| E1 | [../04-prompts/prompts-qwen.md](<../04-prompts/prompts-qwen.md>) | `887fca3a370bd3e41419865b0e5798003c4537ee2025774d2c2fff342844ef64` | Sí |
| E2 | [sesiones/JS-001-QW-NEW-01-01/prompt.txt](<sesiones/JS-001-QW-NEW-01-01/prompt.txt>) | `fc92905721f6c1576c6ef51594aef09b1531eb365f79390ce128e12fec503326` | Sí |
| E3 | [../05-resultados/matriz-trazabilidad.md](<../05-resultados/matriz-trazabilidad.md>) | `cefc5cd050530d4e97729a426adea97a644e59057f11c39ac2f9bb51d1833e6a` | No |
| E4 | [../05-resultados/evaluaciones.csv](<../05-resultados/evaluaciones.csv>) | `e0ab3c8180181beaaa63ff5d0313d3e474bfa16475ee54c9c05a7b32fb2c6cd8` | No |
| E5 | [../03-codigo-pruebas/catalogo-nomenclatura.md](<../03-codigo-pruebas/catalogo-nomenclatura.md>) | `ed0aebb5fb691124fafb49e2a65108a8b8559e86bf7b5052b216a6454042bd6c` | No |
| E6 | [enmiendas/ENM-001-cambio-entorno-ollama.md](<enmiendas/ENM-001-cambio-entorno-ollama.md>) | `16398ca2559c715fae5c2a377e4594081a687ca1dbc897be4ff5fbaa60dae5f1` | Sí |
| E7 | [sesiones/PY-001-QW-NEW-12-01/modelo.json](<sesiones/PY-001-QW-NEW-12-01/modelo.json>) | `62550dd7e8be35a207b8cc3ad146e0cf0da606ad61681cbaa25d9e63ba922c1b` | Sí |
| E8 | [../03-codigo-pruebas/Java/JAVA-001-qwen-captura13/JavaHoraActual.java](<../03-codigo-pruebas/Java/JAVA-001-qwen-captura13/JavaHoraActual.java>) | `d52e86a6d65e751d6cce0503b5739d2da80640593523dde597c07a1607b86bf6` | No |
| E9 | [sesiones/JAVA-001-QW-NEW-02-01/manifiesto-evaluacion-sha256.txt](<sesiones/JAVA-001-QW-NEW-02-01/manifiesto-evaluacion-sha256.txt>) | `5fb9253acf85d77106ef3b0e741a7e02bd4f500fe31aaa95e3d847b63700a9b2` | No |
| E10 | [sesiones/PY-001-QW-NEW-10-01/manifiesto-evaluacion-sha256.txt](<sesiones/PY-001-QW-NEW-10-01/manifiesto-evaluacion-sha256.txt>) | `301515ba81e2cf414fada4f2da7dfbc489bd6f327c70d599f921740ddcd428b5` | No |
| E11 | [PY-001.test.py](<PY-001.test.py>) | `079dd4ab99594419ef168c9f29fdb6dfd6b9ab843f43d446f2fab5abfd0a03f7` | Sí |
| E12 | [../06-analisis/resultados-comparativos.md](<../06-analisis/resultados-comparativos.md>) | `d6893b9616399fdb04d805417e7d971869d805df437cc12f96f4d138431ed86e` | No |
| E13 | [Invoke-JS001Comprension.ENM-001.ps1](<Invoke-JS001Comprension.ENM-001.ps1>) | `8b8d14ca52ee1b858ab3a71ef7792ae7cd8a994cff595f35ee4bec714381181b` | Sí |
| E14 | [../02-entorno/evidencias/Pantallazo 14.png](<../02-entorno/evidencias/Pantallazo 14.png>) | `4ef11798a172c89591cac20e2a19dc64cb7db6c2e1b8e06b35e9bfb388b0f3fc` | No |
| E15 | [recuperacion-entorno-python/comparacion-entornos.md](<recuperacion-entorno-python/comparacion-entornos.md>) | `892db99321f1c65b6d8947e5c47cfcc0f7549d476157410a5fe37fc77f69488b` | Sí |

## Acciones antes del paquete

1. Solicitar el Word o la exportación autorizada del hilo del Issue con adjuntos, comentarios del evaluador y la lista de las tres correcciones. Cotejar allí los ocho requisitos y sus criterios de aceptación.
2. Recuperar la asignación de EXP-001 a EXP-003 y los artefactos originales delimitados por sesión. Confirmar por separado qué pruebas se ejecutaron y cuáles solo se propusieron.
3. Revisar la ruta de capitalización inconsistente y resolver las referencias históricas acreditadas con autorización, preservando las evidencias selladas. Completar la revisión de privacidad y decidir qué derivados y originales se entregarán.
4. Una vez autorizado el paquete, definir su inventario, verificar las huellas y comprobar la reproducción en un entorno separado. La aprobación corresponde a la revisión académica posterior.

## Observación académica adicional · OA-01

| Observación de trabajo | Fuente y estado | Evidencia y acción |
| --- | --- | --- |
| Deivy y Lukas estudiaron corpus distintos con Qwen y SonarQube, respectivamente. | **Pendiente de cotejo académico**, con avance documental respaldado por las exportaciones, la configuración de ejemplo y la memoria recibidas de Lukas. | Se concilian hallazgos y métricas y se documenta la diferencia entre el alcance configurado y el exportado. Faltan el Word o hilo original del evaluador y la vinculación de la corrida con la revisión y fuentes efectivas. [Resultados de Lukas](../06-analisis/resultados-sonarqube-lukas.md) · [Matriz metodológica](../06-analisis/relacion-llm-sonarqube.md) |

OA-01 se registra aparte de R01–R08 y deja intactos sus estados. No acredita una correspondencia EXP ni una aprobación académica.

### Huellas documentales de la auditoría anterior

El registro E12 y la tabla siguiente conservan las huellas de sus respectivas instantáneas históricas. Los documentos de la integración actual tienen sus propias entradas en el [manifiesto documental de SonarQube](manifiesto-sonarqube-documentacion-sha256.txt).

| Documento | SHA-256 anterior | SHA-256 actualizado |
| --- | --- | --- |
| [relacion-llm-sonarqube.md](../06-analisis/relacion-llm-sonarqube.md) | Documento nuevo | `642eb283f3337576e3cfe2b36211086c0724cf60351a9eb8f99d7e4a2527b498` |
| [README.md](../README.md) | `ab354058905eb231e8af01f4761e088e5d10419d822f39f26b06344f9b86fafb` | `7960c9e1bc073d9f3a2c6cbdd096ee7b7000d5ba62da60064433458b29358283` |
| [resultados-comparativos.md](../06-analisis/resultados-comparativos.md) | `d6893b9616399fdb04d805417e7d971869d805df437cc12f96f4d138431ed86e` | `d423813e0bc73ef5f016105a18f99dc5e33ac2cb951eea76c1efa5aec1727d6c` |
| [conclusiones.md](../06-analisis/conclusiones.md) | `2b27cfed65bceb86394ac9a179e427a5f4a0308236fb59403e881ce4350e49db` | `6a7b97c64ad2d8f10ae867d92b5007dfacd518143bc957d5d23e74b0f93e2d98` |
| [limitaciones.md](../06-analisis/limitaciones.md) | `2cd6f9ed4577519cc2b2dc8ca1528eb0709f210c8e1861b60ec086373e074781` | `cc4a24999f1debb937b06c58be6831153a218c84e1982ddf30d15636cc336ab4` |
