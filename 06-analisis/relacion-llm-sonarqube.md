# Relación metodológica entre Qwen y SonarQube Cloud

Deivy estudió las respuestas generativas de Qwen en cuatro casos y doce sesiones. Lukas documentó un análisis estático de `fastapi-crudrouter`. Las evidencias recibidas permiten describir ambos métodos y sus resultados dentro de cada corpus. **OA-01 tiene un avance documental y sigue pendiente de cotejo académico.** [Resultados de Qwen](resultados-comparativos.md) · [Resultados de Lukas](resultados-sonarqube-lukas.md) · [Matriz académica](../07-reproducibilidad/cumplimiento-issue-27.md)

## Matriz comparativa

| Dimensión | Qwen 3.5 4B con Ollama · Deivy | SonarQube Cloud · Lukas |
| --- | --- | --- |
| Objetivo | Evaluar explicaciones, diagnósticos y propuestas generadas | Caracterizar la calidad estática de un proyecto |
| Metodología | Prompts y parámetros archivados, evaluación por rúbrica y comprobaciones independientes por caso | Análisis por reglas, exportación de medidas e incidencias por Web API y resumen CSV |
| Corpus | JAVA-001, JS-001, JS-003 y PY-001. Fragmentos Java, JavaScript y Python | `fastapi-crudrouter`, pruebas, workflows y documentación. Avisos en GitHub Actions y JavaScript, con duplicación en Python |
| Comprensión | Evalúa explicaciones de flujo, intención y uso de API | Los mensajes explican una regla y su ubicación. El estudio carece de una evaluación de comprensión |
| Detección de errores | Los diagnósticos generados se contrastaron con sintaxis, compilación, ejecución o trazas según el caso | Dos incidencias de tipo `BUG` localizadas por regla |
| Seguridad | Revisión cualitativa de las observaciones y propuestas sobre entradas, datos o controles | Diecisiete alertas de tipo `VULNERABILITY` en workflows, sin confirmación funcional aportada |
| Optimización | Contraste cualitativo de propuestas y de cambios de comportamiento en los casos documentados | Duplicación por archivo y avisos de mantenibilidad. Sin medición de rendimiento |
| Mantenibilidad | Se examina cómo las propuestas afectan la claridad y el comportamiento del fragmento según el caso | Seis `CODE_SMELL`, valoración `sqale_rating` y medidas de duplicación |
| Correcciones | Algunas variantes literales se verificaron. Hay referencias independientes del evaluador | Las reglas aportan orientaciones. Faltan parches y resultados antes y después |
| Validación funcional | Compilación, trazas, casos sintéticos o dobles según el caso | Conciliación documental de exportaciones. Falta evidencia de pruebas funcionales de los hallazgos |
| Reproducibilidad | Originales, prompts, parámetros, respuestas, evaluaciones y manifiestos | Configuración de ejemplo, comandos, exportaciones y huellas. Falta vincular la corrida y su configuración efectiva a la revisión declarada |
| Fortalezas | Permite examinar razonamientos y probar propuestas concretas | Localiza y agrupa hallazgos por regla, archivo y severidad |
| Limitaciones | La respuesta depende de la solicitud y de la versión y configuración del modelo. Los puntajes dependen de cada rúbrica | La interpretación depende de las fuentes, el alcance y las reglas efectivas. Faltan registros de la corrida, cobertura y Quality Gate |
| Complementariedad | Puede explicar hallazgos y proponer cambios para revisión | Puede localizar hallazgos iniciales y medir su estado después de cambios verificados |

## Correspondencia entre corpus

Los doce originales sellados de Deivy se agrupan en cuatro huellas, una para cada caso. Sus contenidos corresponden a formateo de fechas, registro de usuarios, procesamiento asíncrono y una consulta SQLite. Las rutas de Lukas describen una biblioteca de enrutamiento CRUD con sus pruebas, workflows y documentación. Los estudios usan corpus diferentes. La ausencia del snapshot exacto de Lukas impide cotejar equivalencias de fragmentos o revisiones por bytes. No hubo comparación experimental directa bajo condiciones equivalentes. Los puntajes de rúbrica y los recuentos de reglas se interpretan dentro de sus propios estudios. [Inventario de casos](../03-codigo-pruebas/inventario-pruebas.md) · [Trazabilidad](../05-resultados/matriz-trazabilidad.md) · [Corpus exportado](../reportes_sonarqube/reportes_sonarqube/6.duplicaciones_originales.json)

## Propuesta metodológica futura

Este flujo se propone para un corpus común identificado por revisión y huella, con alcance, versiones, perfil y reglas registrados. Queda como propuesta documental.

1. Analizar el código mediante SonarQube.
2. Identificar los hallazgos y sus reglas.
3. Utilizar un LLM para explicar los hallazgos con el contexto del código.
4. Generar propuestas de corrección.
5. Revisar manualmente las propuestas y su pertinencia.
6. Ejecutar pruebas independientes sobre el comportamiento afectado.
7. Reanalizar el código con SonarQube bajo condiciones equivalentes.
8. Comparar los resultados antes y después con las revisiones, pruebas y hallazgos de ambos análisis.

Para OA-01 quedan pendientes la fuente original del evaluador y la vinculación verificable entre la corrida, la revisión y las fuentes efectivas de Lukas. La evidencia actual permite comparar métodos y documentar sus límites. [Brechas de reproducibilidad](resultados-sonarqube-lukas.md)
