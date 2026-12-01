# Auditoría previa al empaquetado académico

## Nota complementaria de validación aislada

Se conservaron los tres registros de `VerifyTemplates`: la base de 22 archivos con código `1`, la copia previa de 31 con código `0` y la nueva comprobación autorizada de 31 con código `0`. Las dos copias ampliadas verificaron doce plantillas. Los nueve prompts adicionales y el manifiesto independiente de validación se documentaron sin reemplazar el inventario ni los manifiestos históricos. [Informe de consolidación](validacion-nucleo-reproducible.md)

## Línea base y alcance

Se cotejaron las 361 rutas del plan existente contra el árbol actual, incluidas 334 sin seguimiento. Cada ruta se clasificó por función y elegibilidad de entrega. Git se usó para verificar seguimiento, no como lista de inclusión. Coinciden 266 entradas SHA-256 de 30 manifiestos, 12 sesiones completas y 18 registros CSV. De los 47 archivos catalogados, 34 tienen protección directa. Los 14 pantallazos tienen estructura PNG reconocible y se calcularon sus huellas actuales. El Pantallazo 14 coincide además con E14. Para los otros 13, la comprobación acredita existencia e invariancia durante esta auditoría; no sustituye una huella histórica externa. El índice de Git está vacío.

## Licencias, autoría y permisos

| Material | Evidencia local y decisión |
| --- | --- |
| Proyecto y documentación | No se encontró LICENSE, COPYING ni licencia de proyecto declarada en package.json o el README. La marca private de npm evita publicación accidental por ese mecanismo y no concede derechos. Confirmar titular, permiso de entrega y, para modalidad pública, licencia autorizada. No se asignó licencia. |
| Código original, variantes y arneses | El catálogo acredita roles y algunas procedencias, incluidos blobs históricos, propuestas de Qwen y referencias del evaluador. Los commits y la autoría técnica no prueban titularidad patrimonial ni permiso general de redistribución. Solicitar declaración del autor y autorización para contribuciones o materiales de terceros. |
| Qwen 3.5 4B, Q4_K_M | Los metadatos archivados declaran Apache-2.0 y conservan el texto de licencia en la ficha del modelo. La transición verificó el componente de licencia del manifiesto interno. La declaración corresponde al artefacto modelado; no licencia el proyecto ni determina por sí sola los derechos sobre las respuestas. Se propone distribuir metadatos aprobados y excluir pesos y binarios. [Ficha](../01-modelo/seleccion-modelo.md) · [Transición](transicion-ollama-04019/comparacion-entornos.md) |
| Ollama | Las versiones 0.40.18 y 0.40.19 están registradas. La instalación local contiene avisos de componentes como Go, llama.cpp y cpp-httplib. No se localizó en esa instalación o el repositorio un texto de licencia principal atribuible inequívocamente al binario de Ollama. Su licencia de distribución queda pendiente de acreditar con los avisos de la versión exacta. El binario queda fuera del paquete propuesto. |
| Dependencias | package-lock.json contiene solo el proyecto raíz y las suites Node usan módulos integrados. Python usa biblioteca estándar y SQLite del intérprete. PowerShell 7, Node.js 26.13.1, el JDK Temurin 25.0.5.1 y Python/SQLite se instalan por separado. Las versiones históricas de Python y SQLite son 3.14.10/3.50.4, y las posteriores 3.15.2/3.53.4. No se acopian runtimes ni se acredita aquí la licencia exacta de cada binario y sus componentes. Si se fueran a redistribuir, verificar previamente sus licencias y avisos específicos. |
| Respuestas generadas y terceros | No se localizaron términos locales que acrediten autorización general para distribuir las salidas. Revisar derechos sobre el código incorporado, términos aplicables al uso registrado, atribución, capturas de interfaces, transcripciones y datos de ejemplo. Las respuestas de QW-NEW-10 y QW-NEW-12 y los originales con perfiles locales requieren tratamiento separado. No hay artefactos de Lukas autorizados en el corpus. |

La investigación de licencias se limitó a archivos locales. No se consultaron páginas externas. [Catálogo de autoría](../03-codigo-pruebas/catalogo-nomenclatura.md) · [Auditoría de privacidad](auditoria-privacidad-distribucion.md)

## Modalidades y alcance de verificación

**A · Archivo maestro privado.** Propuesta de custodia íntegra de las 361 rutas, incluidos los originales restringidos y el Pantallazo 14, con acceso controlado. Mantener los 30 manifiestos y verificar las 266 entradas. El informe de auditoría se agregaría como documento nuevo fuera de ese conteo. La conservación no implica autorización de distribución.

**B · Paquete académico.** Proyección condicionada a permisos: 308 originales marcados «Sí», con anexo de acceso restringido separado y sin los archivos «Retener» en esta proyección. Se conservan los manifiestos como registros históricos y se explicitan sus entradas ausentes. Los cuatro originales de respuesta, JSON y Markdown de QW-NEW-10 y QW-NEW-12, van solo al anexo si se autoriza. Los archivos con perfiles locales y las imágenes que requieren anonimización quedan retenidos hasta revisar derivados. El Pantallazo 14 queda fuera. La captura estructurada de QW-NEW-01 conserva su función probatoria.

**C · Paquete público.** Selección conservadora de 51 rutas condicionales, principalmente documentación y el mínimo de reproducción. Requiere permiso del titular y revisión de privacidad, licencias y enlaces antes de publicar. Se excluyen originales restringidos, históricos y metadatos retenidos. Los documentos públicos que apunten a archivos omitidos deberán ajustarse en derivados autorizados y acompañarse de un índice de exclusiones. No hay publicación autorizada en este momento.

| Modalidad | Manifiestos históricos verificables íntegramente | Entradas cuyo destino estaría incluido |
| --- | ---: | ---: |
| A, custodia original | 30/30 | 266/266 |
| B, sin anexo ni derivados | 9/30 | 230/266 |
| C, selección condicional | 0/30 | 15/266 |

Las entradas se cuentan por manifiesto, aunque un mismo destino se compruebe varias veces. Para verificar un manifiesto completo debe estar incluido el propio manifiesto y cada uno de sus destinos. Las columnas B y C modelan las listas propuestas; no certifican una copia aún inexistente. Los derivados tendrán huellas propias y se vincularán con la ruta y huella originales. Los manifiestos anteriores serán preservados byte a byte. Nombre y mayúsculas de cada ruta deben mantenerse.

### Cobertura por manifiesto

«Completo» indica que la modalidad contiene el manifiesto y sus destinos. «Parcial» indica que incluye el manifiesto y omite algún destino. «Fuera» indica que se coteja desde A. El anexo de B puede recuperar parte de las entradas omitidas, según sus permisos.

| Manifiesto | B | Destinos B | C | Destinos C |
| --- | --- | ---: | --- | ---: |
| [preparacion-JS-001-QW-NEW-03-01/manifiesto-preliminar-sha256.txt](preparacion-JS-001-QW-NEW-03-01/manifiesto-preliminar-sha256.txt) | Completo | 3/3 | Fuera | 0/3 |
| [preparacion-JS-003/evidencias-referencia/manifiesto-referencia-sha256.txt](preparacion-JS-003/evidencias-referencia/manifiesto-referencia-sha256.txt) | Completo | 7/7 | Fuera | 0/7 |
| [preparacion-PY-001/manifiesto-preparacion-sha256.txt](preparacion-PY-001/manifiesto-preparacion-sha256.txt) | Parcial | 14/15 | Fuera | 5/15 |
| [recuperacion-entorno-python/manifiesto-recuperacion-sha256.txt](recuperacion-entorno-python/manifiesto-recuperacion-sha256.txt) | Fuera | 1/6 | Fuera | 0/6 |
| [sesiones/JAVA-001-QW-NEW-02-01/manifiesto-evaluacion-sha256.txt](sesiones/JAVA-001-QW-NEW-02-01/manifiesto-evaluacion-sha256.txt) | Parcial | 20/22 | Fuera | 1/22 |
| [sesiones/JAVA-001-QW-NEW-02-01/manifiesto-sha256.txt](sesiones/JAVA-001-QW-NEW-02-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 1/8 |
| [sesiones/JS-001-QW-NEW-01-01/manifiesto-evaluacion-sha256.txt](sesiones/JS-001-QW-NEW-01-01/manifiesto-evaluacion-sha256.txt) | Completo | 1/1 | Fuera | 0/1 |
| [sesiones/JS-001-QW-NEW-01-01/manifiesto-sha256.txt](sesiones/JS-001-QW-NEW-01-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 1/8 |
| [sesiones/JS-001-QW-NEW-03-01/manifiesto-evaluacion-sha256.txt](sesiones/JS-001-QW-NEW-03-01/manifiesto-evaluacion-sha256.txt) | Parcial | 7/8 | Fuera | 0/8 |
| [sesiones/JS-001-QW-NEW-03-01/manifiesto-sha256.txt](sesiones/JS-001-QW-NEW-03-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 1/8 |
| [sesiones/JS-001-QW-NEW-04-01/manifiesto-evaluacion-sha256.txt](sesiones/JS-001-QW-NEW-04-01/manifiesto-evaluacion-sha256.txt) | Parcial | 10/11 | Fuera | 0/11 |
| [sesiones/JS-001-QW-NEW-04-01/manifiesto-sha256.txt](sesiones/JS-001-QW-NEW-04-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 1/8 |
| [sesiones/JS-003-QW-NEW-05-01/manifiesto-evaluacion-sha256.txt](sesiones/JS-003-QW-NEW-05-01/manifiesto-evaluacion-sha256.txt) | Completo | 1/1 | Fuera | 0/1 |
| [sesiones/JS-003-QW-NEW-05-01/manifiesto-sha256.txt](sesiones/JS-003-QW-NEW-05-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 1/8 |
| [sesiones/JS-003-QW-NEW-06-01/manifiesto-evaluacion-sha256.txt](sesiones/JS-003-QW-NEW-06-01/manifiesto-evaluacion-sha256.txt) | Completo | 10/10 | Fuera | 0/10 |
| [sesiones/JS-003-QW-NEW-06-01/manifiesto-sha256.txt](sesiones/JS-003-QW-NEW-06-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 1/8 |
| [sesiones/JS-003-QW-NEW-07-01/manifiesto-evaluacion-sha256.txt](sesiones/JS-003-QW-NEW-07-01/manifiesto-evaluacion-sha256.txt) | Completo | 17/17 | Fuera | 0/17 |
| [sesiones/JS-003-QW-NEW-07-01/manifiesto-sha256.txt](sesiones/JS-003-QW-NEW-07-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 1/8 |
| [sesiones/JS-003-QW-NEW-08-01/manifiesto-evaluacion-sha256.txt](sesiones/JS-003-QW-NEW-08-01/manifiesto-evaluacion-sha256.txt) | Completo | 9/9 | Fuera | 0/9 |
| [sesiones/JS-003-QW-NEW-08-01/manifiesto-sha256.txt](sesiones/JS-003-QW-NEW-08-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 1/8 |
| [sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/manifiesto-verificacion-sha256.txt](sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/manifiesto-verificacion-sha256.txt) | Completo | 1/1 | Fuera | 0/1 |
| [sesiones/PY-001-QW-NEW-09-01/manifiesto-evaluacion-sha256.txt](sesiones/PY-001-QW-NEW-09-01/manifiesto-evaluacion-sha256.txt) | Completo | 9/9 | Fuera | 0/9 |
| [sesiones/PY-001-QW-NEW-09-01/manifiesto-sha256.txt](sesiones/PY-001-QW-NEW-09-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 0/8 |
| [sesiones/PY-001-QW-NEW-10-01/manifiesto-evaluacion-sha256.txt](sesiones/PY-001-QW-NEW-10-01/manifiesto-evaluacion-sha256.txt) | Parcial | 12/13 | Fuera | 0/13 |
| [sesiones/PY-001-QW-NEW-10-01/manifiesto-sha256.txt](sesiones/PY-001-QW-NEW-10-01/manifiesto-sha256.txt) | Parcial | 5/8 | Fuera | 0/8 |
| [sesiones/PY-001-QW-NEW-11-01/manifiesto-evaluacion-sha256.txt](sesiones/PY-001-QW-NEW-11-01/manifiesto-evaluacion-sha256.txt) | Parcial | 12/13 | Fuera | 0/13 |
| [sesiones/PY-001-QW-NEW-11-01/manifiesto-sha256.txt](sesiones/PY-001-QW-NEW-11-01/manifiesto-sha256.txt) | Parcial | 7/8 | Fuera | 0/8 |
| [sesiones/PY-001-QW-NEW-12-01/manifiesto-evaluacion-sha256.txt](sesiones/PY-001-QW-NEW-12-01/manifiesto-evaluacion-sha256.txt) | Parcial | 12/13 | Fuera | 0/13 |
| [sesiones/PY-001-QW-NEW-12-01/manifiesto-sha256.txt](sesiones/PY-001-QW-NEW-12-01/manifiesto-sha256.txt) | Parcial | 5/8 | Fuera | 0/8 |
| [transicion-ollama-04019/manifiesto-transicion-sha256.txt](transicion-ollama-04019/manifiesto-transicion-sha256.txt) | Fuera | 4/11 | Fuera | 1/11 |

## Pruebas independientes y límite de las exclusiones

El núcleo enumerado como obligatorio permite, si se autorizan sus fuentes, lanzar las suites JS-001 y JS-003 con Node.js, y el arnés PY-001 con Python y SQLite sintético. Para Java, seguir la guía y compilar cada artefacto en su propio directorio con el nombre exigido por la clase. Las fuentes del núcleo incluyen el original archivado, la propuesta estructurada, la propuesta histórica fallida y la referencia independiente. Los resultados históricos incluyen un fallo esperado. La selección conserva también el catálogo, el ejecutor ENM-001, las ocho capturas de código Java/JavaScript y el original Python activo requeridos para resolver las doce plantillas en seco. Esa comprobación coteja nueve prompts archivados desde el ejecutor; para comprobar los otros tres se necesitan sus capturas de prompt o el archivo maestro.

Excluir respuestas restringidas impide verificar su Markdown y JSON íntegros sin el anexo. Los informes conservan el juicio cualitativo y las métricas como evidencia secundaria. Las pruebas de referencia pueden correr sin las respuestas. Repetir la evaluación literal de una propuesta exige disponer de su extracción aprobada, sus pruebas y la evidencia correspondiente. Se preservan manifiestos originales y sus relaciones en el maestro. No se ejecutaron pruebas, inferencias, cargas ni SonarQube durante esta auditoría. [Plan y comandos](plan-paquete-entrega.md) · [Guía](<paso a paso.md>)

## Archivos imprescindibles sin seguimiento

Este es el mínimo ejecutable para las comprobaciones descritas. El conjunto de custodia añade todos los originales, evidencias y manifiestos candidatos. Los permisos del mínimo también requieren confirmación.

- `03-codigo-pruebas/Java/JAVA-001-qwen-captura13/JavaHoraActual.java`
- `03-codigo-pruebas/Java/JavaHoraActualEvaluadorOllama.java`
- `03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_final.js`
- `04-prompts/prompts-qwen.md`
- `07-reproducibilidad/Invoke-JS001Comprension.ENM-001.ps1`
- `07-reproducibilidad/JS-001-final.test.cjs`
- `07-reproducibilidad/JS-003.test.cjs`
- `07-reproducibilidad/preparacion-PY-001/referencia_evaluador.py`
- `07-reproducibilidad/PY-001.test.py`
- `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java`
- `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/propuesta-qwen.java`
- `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/codigo-original.js`
- `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/codigo-original.js`
- `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/codigo-original.js`
- `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/codigo-original.js`
- `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/codigo-original.js`
- `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/codigo-original.js`
- `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/codigo-original.js`

## Brechas y criterios de aceptación

R01–R08 y OA-01 conservan sus estados. Persisten la falta de asignación respaldada de EXP-001 a EXP-003, el Word o hilo original del evaluador, los prompts históricos, la lista de las tres correcciones académicas y el corpus, configuración y salidas de SonarQube de Lukas. El Issue #27 sigue pendiente de aprobación académica. [Matriz](cumplimiento-issue-27.md) · [OA-01](../06-analisis/relacion-llm-sonarqube.md)

Antes de crear una copia independiente: autorizar modalidad y destinatarios, acreditar derechos, decidir el anexo, cerrar la revisión de privacidad y aprobar la lista exacta. Después de la autorización, copiar desde el árbol auditado por lista explícita, verificar integridad fuera del repositorio, documentar ausencias esperadas y preservar las huellas originales y derivadas. Aceptar la entrega solo cuando se verifiquen los manifiestos aplicables, la navegación y las pruebas permitidas con las versiones acordadas. No se crearon copias ni ZIP.

## Huellas actuales de pantallazos

| Archivo | SHA-256 |
| --- | --- |
| `02-entorno/evidencias/Pantallazo 1.png` | `f0ae25c19d67df3e3b988f406273e57f52e6ad5cbecd5d11f18638eb9d94af21` |
| `02-entorno/evidencias/Pantallazo 2.png` | `ad567706bfe432884f16e7fd8671ba31221e090d0f5103a57fe4e57272295d09` |
| `02-entorno/evidencias/Pantallazo 3.png` | `f4a2cb6fd9f6b1c036710706154a16cb0509ff40e3d41a6a957a805946ac044f` |
| `02-entorno/evidencias/Pantallazo 4.png` | `a1cc97ec8f45abd244cc8de753e025d3aa7b0145284dd236ad37bcceafd58713` |
| `02-entorno/evidencias/Pantallazo 5.png` | `7ef95dd7c13d02506c1d802f8da3821794da752f27692a88f2d7e98abec35a54` |
| `02-entorno/evidencias/Pantallazo 6.png` | `43b02a043e21283888f372d57cd911d0f0c8b05058baf749e395b61ed7ac1b0a` |
| `02-entorno/evidencias/Pantallazo 7.png` | `3763e019f1cb63d2c9a58a15baa563e0ec0137b9faf1488287b2a17d05717959` |
| `02-entorno/evidencias/Pantallazo 8.png` | `5978b546df57223395304d3ee477e4603a8e700511a4b43627106c77445b0b27` |
| `02-entorno/evidencias/Pantallazo 9.png` | `928feb9b67bc5ea0dee2c8ab66610ce45c8c3707199cf415dd76d5accb06895b` |
| `02-entorno/evidencias/Pantallazo 10.png` | `5ab29c05f485974d1f93af66da0ac9f126fd00daa762e4d3786bb8bd37457cc2` |
| `02-entorno/evidencias/Pantallazo 11.png` | `0f85d41952a429372828759026e660ba031bed7810868c4d6dc13f0d23b6fce6` |
| `02-entorno/evidencias/Pantallazo 12.png` | `d0f711aa2bb8b8b3caf84167ce4a38cd3187a48886c56ef1cec2f4cf48d64d76` |
| `02-entorno/evidencias/Pantallazo 13.png` | `898ec6b7723856aea3676f13fa232ca5b1083c3b3f7692baadcf11e93745dc48` |
| `02-entorno/evidencias/Pantallazo 14.png` | `4ef11798a172c89591cac20e2a19dc64cb7db6c2e1b8e06b35e9bfb388b0f3fc` |

## Inventario clasificado

En A se conservan las 361 rutas. En B, «Sí» es candidato con revisión y autorización previas. En C, «Cond.» indica inclusión posible tras autorización pública. La columna Git describe seguimiento local.

- Documentación académica: 29.
- Evidencia experimental: 247.
- Evidencia histórica: 10.
- Evidencia restringida: 4.
- Excluido de la distribución propuesta: 1.
- Obligatorio para reproducibilidad: 22.
- Pendiente de autorización: 48.

| Ruta original | Clasificación | Git | B | C |
| --- | --- | --- | --- | --- |
| `.gitattributes` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `.gitignore` | Pendiente de autorización | Rastreado | Retener | — |
| `01-modelo/seleccion-modelo.md` | Documentación académica | Rastreado | Sí | Cond. |
| `02-entorno/configuracion.md` | Documentación académica | Rastreado | Sí | Cond. |
| `02-entorno/evidencias/Pantallazo 1.png` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `02-entorno/evidencias/Pantallazo 10.png` | Evidencia histórica | Sin seguimiento | Sí | — |
| `02-entorno/evidencias/Pantallazo 11.png` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `02-entorno/evidencias/Pantallazo 12.png` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `02-entorno/evidencias/Pantallazo 13.png` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `02-entorno/evidencias/Pantallazo 14.png` | Excluido de la distribución propuesta | Sin seguimiento | — | — |
| `02-entorno/evidencias/Pantallazo 2.png` | Evidencia histórica | Sin seguimiento | Sí | — |
| `02-entorno/evidencias/Pantallazo 3.png` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `02-entorno/evidencias/Pantallazo 4.png` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `02-entorno/evidencias/Pantallazo 5.png` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `02-entorno/evidencias/Pantallazo 6.png` | Evidencia histórica | Sin seguimiento | Sí | — |
| `02-entorno/evidencias/Pantallazo 7.png` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `02-entorno/evidencias/Pantallazo 8.png` | Evidencia histórica | Sin seguimiento | Sí | — |
| `02-entorno/evidencias/Pantallazo 9.png` | Evidencia histórica | Sin seguimiento | Sí | — |
| `02-entorno/instalacion.md` | Documentación académica | Rastreado | Sí | Cond. |
| `03-codigo-pruebas/catalogo-nomenclatura.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `03-codigo-pruebas/inventario-pruebas.md` | Documentación académica | Rastreado | Sí | Cond. |
| `03-codigo-pruebas/Java/GeneradorReporte.java` | Evidencia histórica | Rastreado | Sí | — |
| `03-codigo-pruebas/Java/JAVA-001-qwen-captura13/JavaHoraActual.java` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `03-codigo-pruebas/Java/JavaHoraActual.java` | Evidencia histórica | Rastreado | Sí | — |
| `03-codigo-pruebas/Java/JavaHoraActualCorrecciones.java` | Evidencia histórica | Rastreado | Sí | — |
| `03-codigo-pruebas/Java/JavaHoraActualEvaluadorOllama.java` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `03-codigo-pruebas/Java/JavaHoraActualFinal.java` | Evidencia histórica | Sin seguimiento | Sí | — |
| `03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_final.js` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_modificado.js` | Evidencia histórica | Rastreado | Sí | — |
| `03-codigo-pruebas/javascript/JS-001 — Registro de usuarios.js` | Pendiente de autorización | Rastreado | Retener | — |
| `03-codigo-pruebas/javascript/JS-003-codigo-pruebas.js` | Obligatorio para reproducibilidad | Rastreado | Sí | Cond. |
| `03-codigo-pruebas/Python/03-codigo-prueba-corregido.py` | Obligatorio para reproducibilidad | Rastreado | Sí | Cond. |
| `03-codigo-pruebas/Python/03-codigo-prueba.py` | Obligatorio para reproducibilidad | Rastreado | Sí | Cond. |
| `04-prompts/comprension.md` | Documentación académica | Rastreado | Sí | Cond. |
| `04-prompts/errores.md` | Documentación académica | Rastreado | Sí | Cond. |
| `04-prompts/optimizacion.md` | Documentación académica | Rastreado | Sí | Cond. |
| `04-prompts/prompts-codex.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `04-prompts/prompts-qwen.md` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `04-prompts/seguridad.md` | Documentación académica | Rastreado | Sí | Cond. |
| `05-resultados/evaluaciones.csv` | Documentación académica | Rastreado | Sí | Cond. |
| `05-resultados/indice-evidencias.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `05-resultados/JAVA-001.md` | Pendiente de autorización | Rastreado | Retener | — |
| `05-resultados/JAVA-002.md` | Documentación académica | Rastreado | Sí | Cond. |
| `05-resultados/JS-001-fallos-qwen.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `05-resultados/JS-001-prueba-ollama.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `05-resultados/JS-001.md` | Documentación académica | Rastreado | Sí | Cond. |
| `05-resultados/JS-003.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `05-resultados/matriz-trazabilidad.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `05-resultados/PY-001.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `06-analisis/conclusiones.md` | Documentación académica | Rastreado | Sí | Cond. |
| `06-analisis/evaluacion.md` | Documentación académica | Rastreado | Sí | Cond. |
| `06-analisis/limitaciones.md` | Documentación académica | Rastreado | Sí | Cond. |
| `06-analisis/relacion-llm-sonarqube.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `06-analisis/resultados-comparativos.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/auditoria-privacidad-distribucion.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/cumplimiento-issue-27.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/enmiendas/ENM-001-cambio-entorno-ollama.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/Invoke-JS001Comprension.ENM-001.ps1` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/Invoke-JS001Comprension.ps1` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/JS-001-final.test.cjs` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/JS-003.test.cjs` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/paso a paso.md` | Documentación académica | Rastreado | Sí | Cond. |
| `07-reproducibilidad/plan-paquete-entrega.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/codigo-original.js` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/comprobar-equivalencia.cjs` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/manifiesto-preliminar-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/README.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-03-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-001-QW-NEW-04-01/plan-evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/comandos.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/manifiesto-referencia-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/pruebas.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/pruebas.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/sintaxis.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/sintaxis.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/version.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-003/evidencias-referencia/version.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-JS-003/plan-evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/contrato-sintetico.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/comandos.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/entorno-python.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/entorno-python.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/plantillas.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/plantillas.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/pruebas.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/evidencias-referencia/pruebas.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/manifiesto-preparacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/plan-evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/preparacion-PY-001/referencia_evaluador.py` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/PY-001.test.py` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/recuperacion-entorno-python/comandos.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/recuperacion-entorno-python/comparacion-entornos.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/recuperacion-entorno-python/entorno-actual.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/recuperacion-entorno-python/entorno-anterior.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/recuperacion-entorno-python/manifiesto-recuperacion-sha256.txt` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/recuperacion-entorno-python/pruebas.stderr.txt` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/recuperacion-entorno-python/pruebas.stdout.txt` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/codigo-original.java` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/comandos.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/control-parse.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/control-parse.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/integridad.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/java-version.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/java-version.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/javac-version.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/javac-version.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/original-java.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/original-java.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/original-javac.stderr.txt` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/original-javac.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-1-java.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-1-java.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-1-javac.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-1-javac.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-2-java.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-2-java.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-2-javac.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evidencias-compilacion/propuesta-2-javac.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/propuesta-qwen.java` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/codigo-original.js` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/codigo-original.js` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/comandos.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/comportamiento.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/comportamiento.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/sintaxis.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/sintaxis.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/version.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evidencias-ejecucion/version.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/codigo-original.js` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/comandos.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/complementarias.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/complementarias.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/comprobar-entradas.cjs` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/previstas.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/previstas.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/sintaxis.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/sintaxis.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/version.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evidencias-ejecucion/version.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/codigo-original.js` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/codigo-original.js` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/comandos.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/JS-003-propuesta-qwen.test.cjs` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/node.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/node.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/propuesta.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/propuesta.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/referencia.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evidencias-ejecucion/referencia.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/propuesta-qwen.js` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/codigo-original.js` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/bloque-qwen.js` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/comandos.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/diferencias-modelo.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pagado.js` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pagado.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pagado.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pendiente.js` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pendiente.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/ejemplo-pendiente.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/equivalencia.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/equivalencia.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/JS-003-equivalencia.test.cjs` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/node.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/node.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/referencia.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evidencias-ejecucion/referencia.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/codigo-original.js` | Obligatorio para reproducibilidad | Sin seguimiento | Sí | Cond. |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/comandos.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/cuerpos-json.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/cuerpos-json.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/JS-003-cuerpos-json.test.cjs` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/node.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/node.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/referencia.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evidencias-ejecucion/referencia.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/codigo-original.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/comandos.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/comprobar_sqlite.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/entorno.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/entorno.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/manifiesto-verificacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/referencia.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/referencia.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/sqlite.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/sqlite.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evidencias-ejecucion/verificacion-independiente.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/codigo-original.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/comandos.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/comprobar-solucion.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/extraccion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/metricas.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/referencia.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/referencia.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/solucion-qwen.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/solucion.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/solucion.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/suite-qwen.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/suite.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/evidencias-evaluacion/suite.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/respuesta.json` | Evidencia restringida | Sin seguimiento | Anexo | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/respuesta.md` | Evidencia restringida | Sin seguimiento | Anexo | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-10-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/codigo-original.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/comandos.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/comprobar-contexto.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/comprobar-propuesta.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/contexto.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/contexto.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/extraccion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/metricas.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/propuesta-qwen.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/propuesta.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/propuesta.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/referencia.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/evidencias-evaluacion/referencia.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/respuesta.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/respuesta.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-11-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/codigo-original.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/ejecucion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/entorno.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evaluacion.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/comandos.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/comprobar-sqlite.py` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/contexto.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/contexto.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/extraccion.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/fragmento-defensivo-1.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/fragmento-defensivo-2.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/metricas.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/referencia.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/referencia.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/sqlite.stderr.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/evidencias-evaluacion/sqlite.stdout.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/manifiesto-evaluacion-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/manifiesto-sha256.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/prompt.txt` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/respuesta.json` | Evidencia restringida | Sin seguimiento | Anexo | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/respuesta.md` | Evidencia restringida | Sin seguimiento | Anexo | — |
| `07-reproducibilidad/sesiones/PY-001-QW-NEW-12-01/solicitud.json` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/transicion-ollama-04019/comandos.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/transicion-ollama-04019/comparacion-entornos.md` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/transicion-ollama-04019/diferencias-modelo.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/transicion-ollama-04019/entorno-actual.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/transicion-ollama-04019/entorno-anterior.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/transicion-ollama-04019/manifiesto-transicion-sha256.txt` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/transicion-ollama-04019/modelo-actual.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/transicion-ollama-04019/modelo-anterior.json` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `07-reproducibilidad/transicion-ollama-04019/revision-ejecutor.diff` | Evidencia experimental | Sin seguimiento | Sí | — |
| `07-reproducibilidad/transicion-ollama-04019/verificacion-plantillas.stdout.txt` | Pendiente de autorización | Sin seguimiento | Retener | — |
| `package-lock.json` | Pendiente de autorización | Rastreado | Retener | — |
| `package.json` | Obligatorio para reproducibilidad | Rastreado | Sí | Cond. |
| `README.md` | Documentación académica | Sin seguimiento | Sí | Cond. |
