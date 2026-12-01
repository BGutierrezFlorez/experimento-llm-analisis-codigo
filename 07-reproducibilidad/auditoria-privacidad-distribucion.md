# Auditoría de privacidad y distribución · Issue #27

## Alcance y línea base

Revisión local del repositorio y de su configuración Git local, sin transferir archivos a servicios externos. Se cotejaron 12 sesiones ejecutadas y evaluadas, 18 registros CSV, 266 comprobaciones SHA-256 de 30 manifiestos, 47 archivos catalogados, 34 directamente protegidos y las 15 huellas documentales del informe del Issue #27. El índice de Git estaba vacío. Se revisaron visualmente los 14 pantallazos y se cribaron 344 archivos de texto UTF-8, incluidos los 60 Markdown existentes antes de este informe. El cribado incluyó transcripciones, archivos de entorno, solicitudes y respuestas, registros, configuraciones y archivos de puntos. La configuración local de Git se inspeccionó por categorías de claves y patrones, sin copiar sus valores.

## Rutas y portabilidad

Se corrigió una sola referencia de [errores.md](../04-prompts/errores.md) hacia el [prompt archivado de QW-NEW-06](sesiones/JS-003-QW-NEW-06-01/prompt.txt). La referencia anterior usaba minúsculas en el segmento de la sesión. El archivo real se llama `prompt.txt` y su directorio usa `JS-003-QW-NEW-06-01`. Se verificó la capitalización enumerando cada componente en disco, una comprobación independiente del comportamiento tolerante de Windows. El documento de categorías carece de protección directa en los manifiestos; la captura conserva su huella.

El cribado de 949 destinos locales Markdown (enlaces en línea, definiciones de referencia y atributos HTML reconocidos) detectó cinco diferencias de capitalización, incluida la corregida. En ese alcance no aparecieron destinos inexistentes según la resolución ordinaria, separadores invertidos en enlaces, destinos absolutos locales ni rutas relativas que salieran del repositorio. Los enlaces web se identificaron sin consultarlos y quedaron fuera de la comprobación de destinos.

| Referencia pendiente | Acción para una revisión posterior |
| --- | --- |
| [Catálogo sellado de Qwen](../04-prompts/prompts-qwen.md), enlace al prompt de QW-NEW-06 | Usar el enlace correcto de este informe como referencia complementaria. El catálogo pertenece al sellado anterior. |
| [Registro Codex](../04-prompts/prompts-codex.md), enlace a la evaluación de QW-NEW-06 | Corregir la capitalización en una intervención autorizada. |
| [Informe JS-003](../05-resultados/JS-003.md), enlaces al prompt y a la evaluación de QW-NEW-06 | Corregir ambos segmentos de sesión en una intervención autorizada. |

Para los destinos pendientes, véanse el [prompt](sesiones/JS-003-QW-NEW-06-01/prompt.txt) y la [evaluación](sesiones/JS-003-QW-NEW-06-01/evaluacion.md) con rutas portables. Las rutas absolutas de los registros históricos son evidencia del equipo original. En cambio, al repetir una comprobación hace falta resolver el intérprete y el directorio de trabajo del equipo receptor, usar los scripts desde la raíz y mantener las rutas relativas que esperan los ejecutores y manifiestos. Los comandos registrados con ubicaciones absolutas de binarios, áreas temporales o unidades anteriores requieren adaptación local antes de reutilizarlos. Las referencias web y las rutas históricas descriptivas se conservan como procedencia. [Guía](<paso a paso.md>) · [Recuperación de entorno](recuperacion-entorno-python/comparacion-entornos.md)

## Revisión visual de pantallazos

Las clasificaciones se refieren a los archivos tal como existen. «Apto» indica que el contenido visible permite proponerlo para entrega académica, sujeto al alcance acordado y a la verificación del paquete. Las demás categorías condicionan o excluyen el original de esa propuesta.

| Archivo | Hallazgo visual y clasificación |
| --- | --- |
| [Pantallazo 1](<../02-entorno/evidencias/Pantallazo 1.png>) | **Requiere copia derivada anonimizada.** Instalador sobre explorador con ruta de perfil, etiquetas de unidades, carpetas y escritorio. Conservar la evidencia de versión y ocultar datos de equipo. |
| [Pantallazo 2](<../02-entorno/evidencias/Pantallazo 2.png>) | **Apto para distribución académica.** Interfaz genérica de inicio de sesión, sin campos rellenados visibles. Su valor es contextual. |
| [Pantallazo 3](<../02-entorno/evidencias/Pantallazo 3.png>) | **Requiere copia derivada anonimizada.** Consola con ruta de perfil y versión del sistema. Preservar la versión de Ollama. |
| [Pantallazo 4](<../02-entorno/evidencias/Pantallazo 4.png>) | **Requiere copia derivada anonimizada.** Ruta de perfil en consola y diálogo de instalación. |
| [Pantallazo 5](<../02-entorno/evidencias/Pantallazo 5.png>) | **Requiere copia derivada anonimizada.** Ruta de perfil, salida de instalación y detalles de herramientas y servicios externos. Conservar solo el contexto pertinente. |
| [Pantallazo 6](<../02-entorno/evidencias/Pantallazo 6.png>) | **Apto para distribución académica.** Diálogo recortado sobre la descarga del modelo, sin identificadores personales visibles. |
| [Pantallazo 7](<../02-entorno/evidencias/Pantallazo 7.png>) | **Requiere copia derivada anonimizada.** Identificador local en el pie. La etiqueta de autenticación en pantalla carece de valor de clave visible. |
| [Pantallazo 8](<../02-entorno/evidencias/Pantallazo 8.png>) | **Requiere revisión humana.** Extracto histórico que menciona datos de ejemplo y contiene afirmaciones del modelo. Confirmar carácter sintético y etiquetar el extracto como parcial. |
| [Pantallazo 9](<../02-entorno/evidencias/Pantallazo 9.png>) | **Apto para distribución académica.** Extracto parcial sobre la edad de prueba y los cambios propuestos, sin identificadores directos visibles. Debe acompañarse de su evaluación. |
| [Pantallazo 10](<../02-entorno/evidencias/Pantallazo 10.png>) | **Requiere revisión humana.** El bloque muestra un nombre y correo de ejemplo. Confirmar su carácter sintético o preparar un derivado sin esos valores. |
| [Pantallazo 11](<../02-entorno/evidencias/Pantallazo 11.png>) | **Requiere copia derivada anonimizada.** IDE con avatar, interfaz de conversación, rutas de equipo y datos de prueba. Preservar el resumen de ejecución y su atribución al evaluador. |
| [Pantallazo 12](<../02-entorno/evidencias/Pantallazo 12.png>) | **Requiere copia derivada anonimizada.** IDE con avatar, árbol local, ruta de terminal y texto histórico del modelo. Conservar el fragmento pertinente. |
| [Pantallazo 13](<../02-entorno/evidencias/Pantallazo 13.png>) | **Requiere copia derivada anonimizada.** Árbol y ruta de terminal visibles. La propuesta histórica tiene valor probatorio y debe acompañarse del resultado de compilación. |
| [Pantallazo 14](<../02-entorno/evidencias/Pantallazo 14.png>) | **Excluir del paquete propuesto.** Consola elevada, ruta del sistema, contexto del equipo y comando introducido en el chat de Ollama. No se observa un secreto evidente. La imagen no acredita que PowerShell ejecutara el comando. La captura estructurada aporta el registro verificable. |

## Texto, configuraciones y distribución

| Artefactos | Clasificación y motivo |
| --- | --- |
| [Informe comparativo](../06-analisis/resultados-comparativos.md), [conclusiones](../06-analisis/conclusiones.md) y [CSV](../05-resultados/evaluaciones.csv) | **Apto para distribución académica.** Resultados y referencias del corpus. Aplicar la política de acceso del destino al publicar enlaces que conduzcan a originales restringidos. |
| [Código e inventario](../03-codigo-pruebas/catalogo-nomenclatura.md), arneses, prompts y solicitudes archivadas | **Requiere revisión humana.** Verificar derechos de distribución, nombres y correos de ejemplo en el contenido y en el código incrustado. La presencia de un correo en datos de prueba no acredita que sea personal. |
| [Transcripción Java](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt), [registros de transición](transicion-ollama-04019/), [recuperación Python](recuperacion-entorno-python/) y registros de entorno de sesión | **Requiere copia derivada anonimizada** para registros que contengan rutas de perfil, árboles locales, cuentas o datos innecesarios de la máquina. Revisar también los campos de ruta en JSON de modelo y las salidas con tracebacks. Conservar versiones, digest, parámetros, comandos reproducibles y códigos de salida. |
| [Captura QW-NEW-10](sesiones/PY-001-QW-NEW-10-01/) y [captura QW-NEW-12](sesiones/PY-001-QW-NEW-12-01/) | **Distribución restringida** para las respuestas originales JSON y Markdown que contienen ejemplos fuera del alcance defensivo. Los informes sellados permiten justificar la evaluación sin exponer esos ejemplos. Los bloques auxiliares, solicitudes y demás archivos se evalúan individualmente. |
| [Atributos Git](../.gitattributes) e [ignorados](../.gitignore) | **Apto para distribución académica** cuando ayuden a reproducir el árbol y su tratamiento de saltos de línea. Fueron los archivos de puntos identificados en el árbol fuera de la base de Git. |
| Base y configuración local de Git | **Excluir del paquete propuesto.** Contienen metadatos operativos y configuración de remoto cuya divulgación es innecesaria. La configuración local consultada mostró una sección de remoto y carecía de configuración local explícita de usuario, credenciales o inclusión en las categorías comprobadas. No se exportarán el historial interno, reflogs ni configuración del equipo. |

El cribado local encontró coincidencias de rutas absolutas en 96 archivos de texto, de rutas con perfil en 27 y de cadenas con formato de correo en 26. Estas categorías pueden solaparse e incluyen ejemplos y metadatos. Los patrones revisados de claves privadas, tokens frecuentes y asignaciones de secretos no dieron coincidencias en el corpus textual. Tampoco se detectaron esos indicadores en la configuración local de Git consultada. Esto deja fuera formatos de secreto no cubiertos, metadatos binarios, información visual poco legible, perfiles externos al repositorio y almacenes de credenciales. La revisión visual y el cribado son complementarios.

## Conservación y condiciones de entrega

Los originales sellados se conservan para trazabilidad. La entrega académica privada puede incluir, con autorización y acceso limitado, originales necesarios para el cotejo, un índice que indique sus restricciones y derivados revisados. La publicación pública requiere una revisión más estricta de procedencia, licencias, datos personales, contenido defensivo y enlaces, además de la autorización correspondiente. El paquete propuesto debe partir de una lista de inclusión explícita y excluir la base Git, configuraciones locales y material que carezca de justificación para el destinatario.

Para una copia autorizada, registrar ruta y SHA-256 del original, finalidad, alcance de la anonimización, fecha, responsable, ruta y SHA-256 propios del derivado. Comprobar legibilidad, metadatos de exportación, ausencia de datos recuperables y utilidad probatoria. Mantener los derivados y su manifiesto separados de las capturas originales. Esta auditoría no generó derivados, no alteró capturas o respuestas y no creó el ZIP definitivo.

## Evidencias recibidas de Lukas

La integración incorpora una memoria técnica, un ZIP y seis archivos sueltos como evidencia de custodia local. El inventario enlaza los originales y detalla sus huellas. Los reportes y la documentación derivada quedan sujetos a revisión antes de su distribución. [Inventario de originales](../06-analisis/resultados-sonarqube-lukas.md#inventario-de-evidencias-recibidas) · [Propuesta de inventario](plan-paquete-entrega.md#materiales-recibidos-de-lukas)

| Dato por revisar | Dónde consta |
| --- | --- |
| Claves y nombre del proyecto, identificador del componente y clave de organización | Memoria, configuración, CSV y JSON. Incluyen `fastapi-crudrouter-eval`, `lukaspardo_fastapi-crudrouter` y `lukaspardo` |
| Claves de incidencias, referencias de componentes y reglas | JSON de incidencias |
| Rutas y ubicaciones en workflows, scripts, pruebas y paquete Python | JSON de incidencias y de duplicación, memoria e informe |
| Fechas de creación y actualización de incidencias y revisión Git declarada | JSON de incidencias y memoria. Las fechas de incidencias no acreditan la fecha de la corrida |

La búsqueda local de patrones no detectó credenciales en claro. La memoria usa marcadores para `SONAR_TOKEN` y atribuye a Lukas la revocación de tokens previos. La revisión debe cubrir también el ZIP, que contiene los mismos bytes que los seis archivos sueltos. La incorporación al inventario no asigna una licencia ni otorga permisos de distribución.
