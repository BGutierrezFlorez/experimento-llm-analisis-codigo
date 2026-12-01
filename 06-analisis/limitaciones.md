# Limitaciones del experimento

## Registros históricos de JAVA-001

- El registro anterior sigue sin prompt literal ni respuesta `Pasted text(20261120-213810).txt`. La correspondencia de la ruta histórica `horaActual.java` queda pendiente.
- La sesión de solo código conserva prompt y respuesta completos. Las ejecuciones verifican los archivos y entradas nominales registrados. El bloque literal de referencia histórica y la rama de fecha inválida siguen sin ejecutar. [Informe JAVA-001](../05-resultados/JAVA-001.md)

## Registro histórico de JS-001

- Las imágenes actuales documentan parte de una respuesta. Quedan pendientes el prompt literal, la identificación del modelo y de la sesión, la respuesta íntegra y el juego anterior de capturas.
- La sonda comprobó la variante local en entradas concretas. Las 16 pruebas corresponden al código final del evaluador y la validación de correo cubre un formato básico. La afirmación de protección frente a inyección carece de prueba específica. [Hallazgos](../05-resultados/JS-001-fallos-qwen.md) · [Ejecución](../05-resultados/JS-001-prueba-ollama.md)

## Metadatos de las sesiones nuevas

- Los archivos archivados registran prompts, solicitudes, parámetros de generación, versión de Ollama, digest del modelo, respuestas y duraciones reportadas. Esto no recupera los metadatos ausentes de los registros históricos. Véase la [matriz de trazabilidad](../05-resultados/matriz-trazabilidad.md).

## Limitaciones metodológicas vigentes

- Los tiempos reportados por Ollama y los intervalos de ejecución no constituyen una medición comparable de latencia entre condiciones. No hay repeticiones controladas ni caracterización exhaustiva del contexto efectivo. Las valoraciones y las pruebas respaldan solo los casos documentados; no justifican generalización ni atribución causal al formato del prompt.
- JAVA-002 sigue sin identificar. El generador CSV carece de una sesión experimental atribuible. PY-001 cuenta con cuatro sesiones nuevas y carece de una inferencia histórica recuperada. JS-003 tiene sesiones evaluadas de comprensión, detección de errores, optimización y seguridad. Las pruebas con dobles caracterizan la función bajo los escenarios sintéticos. El tratamiento de HTTP 404/500, datos incompletos e identificadores queda sujeto al contrato del servicio. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evaluacion.md). [Inventario](../03-codigo-pruebas/inventario-pruebas.md)
- El experimento con Qwen y el análisis de Lukas con SonarQube usaron código distinto y se realizaron de forma independiente. Sus resultados todavía no constituyen una comparación directa.

- La comparación en `JS-003-QW-NEW-07-01` cubre dos escenarios simulados y confirma su rechazo. Los ejemplos de Qwen imprimen resultados de ramas aisladas. [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evaluacion.md).

- La revisión de seguridad de JS-003 cubre el fragmento y trazas simuladas. La autenticación, autorización y el impacto de cambios de ruta requieren evidencia del backend. [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evaluacion.md).

- PY-001 es un caso experimental nuevo basado en un artefacto histórico. La documentación local carece de una inferencia histórica recuperada. Las comprobaciones de SQLite usan datos sintéticos o una base temporal y caracterizan el entorno de pruebas. El comportamiento del original se verificó mediante análisis sintáctico. [Evaluación independiente](../07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evaluacion.md).

## Alcance de la consolidación

- Se evaluó un modelo en cuatro casos. La distribución fue desigual: siete sesiones JavaScript, cuatro Python y una Java. Hubo una ejecución por combinación de caso y categoría seleccionada.
- Los instrumentos cuantitativos difieren en sus criterios y máximos. Las seis valoraciones cualitativas carecen de puntuación. El conjunto no permite estimar precisión general ni representa estadísticamente otros programas, modelos o despliegues.
- Los casos funcionales usan datos sintéticos y dobles. Quedan fuera verificaciones contra sistemas reales y mediciones de rendimiento del código generado.
- Las solicitudes fijan semilla y parámetros, pero el diseño no verifica determinismo absoluto. Cambiaron las versiones de Ollama, Python y SQLite y la ubicación del repositorio. ENM-001 documenta el motor y la recuperación documenta el entorno de evaluación. Los grupos carecen de un contraste causal controlado. [ENM-001](../07-reproducibilidad/enmiendas/ENM-001-cambio-entorno-ollama.md) · [Entorno Python](../07-reproducibilidad/recuperacion-entorno-python/comparacion-entornos.md)
- Las seis filas históricas se conservan como valoraciones por criterio y algunas capturas históricas siguen incompletas. EXP-001, EXP-002 y EXP-003 carecen de correspondencia confirmada. [Trazabilidad](../05-resultados/matriz-trazabilidad.md)

Las exportaciones aportadas permiten verificar hallazgos y medidas de Lukas. La clave y el alcance de la exportación difieren de la configuración entregada. Faltan el código exacto, el vínculo con el commit declarado y los registros de la corrida. Los corpus distintos limitan la comparación al método. [Discrepancias y evidencia](resultados-sonarqube-lukas.md) · [Comparación metodológica](relacion-llm-sonarqube.md)
