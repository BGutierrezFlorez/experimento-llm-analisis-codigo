# Experimento de análisis contextual de código con Qwen

Este proyecto académico del Issue #27 evalúa cómo Qwen 3.5 4B interpreta fragmentos de código, identifica errores y propone correcciones. Compara sus diagnósticos con el código original y con resultados de compilación o ejecución. La fase experimental está completa. Las doce sesiones nuevas están ejecutadas y evaluadas. El CSV contiene 18 registros, seis históricos y doce experimentales. La [ficha del modelo](01-modelo/seleccion-modelo.md) describe `qwen3.5:4b`; las capturas conservan los parámetros efectivos y los metadatos del modelo. El historial previo se mantiene separado.

## Alcance

El proyecto académico no tiene un repositorio remoto oficial publicado. El remoto local `origin` apunta a una cuenta personal y no acredita propiedad ni publicación oficial. **Issue #27** se usa aquí como referencia académica, sin atribuirlo a ese remoto. Los enlaces a revisiones anteriores documentan [procedencia histórica](05-resultados/JAVA-001.md#procedencia-de-los-archivos-java).

El experimento con Qwen y el análisis de Lukas con SonarQube utilizaron código distinto y se realizaron de manera independiente. Sus resultados todavía no constituyen una comparación directa entre herramientas.

## Estructura

| Ruta | Contenido actual |
|---|---|
| `01-modelo/` | [Selección y características del modelo](01-modelo/seleccion-modelo.md). |
| `02-entorno/` | [Configuración reportada](02-entorno/configuracion.md), [instalación respaldada por capturas](02-entorno/instalacion.md) y capturas locales. |
| `03-codigo-pruebas/` | Ejemplos de Java, JavaScript y Python, variantes disponibles e [inventario de casos](03-codigo-pruebas/inventario-pruebas.md). |
| `04-prompts/` | Inventario por categoría: [comprensión](04-prompts/comprension.md), [errores](04-prompts/errores.md), [optimización](04-prompts/optimizacion.md) y [seguridad](04-prompts/seguridad.md). El [catálogo](04-prompts/prompts-qwen.md) distingue los prompts históricos de las doce plantillas ejecutadas. |
| `05-resultados/` | [Índice de evidencias](05-resultados/indice-evidencias.md), [matriz de trazabilidad](05-resultados/matriz-trazabilidad.md), informes, [registro histórico y experimental](05-resultados/evaluaciones.csv) y [transcripción íntegra de la sesión de solo código](05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt). |
| `06-analisis/` | [Evaluación](06-analisis/evaluacion.md), [limitaciones](06-analisis/limitaciones.md) y [conclusiones](06-analisis/conclusiones.md). |
| `07-reproducibilidad/` | [Guía de ejecución](<07-reproducibilidad/paso a paso.md>) [suite de JS-001](07-reproducibilidad/JS-001-final.test.cjs), preparaciones previas y [capturas por sesión](07-reproducibilidad/sesiones/). |

## Estado experimental

La [comparación de las doce sesiones](06-analisis/resultados-comparativos.md) reúne seis evaluaciones cuantitativas, seis cualitativas y los enlaces a cada captura. Ollama 0.40.18 corresponde al grupo A y Ollama 0.40.19 al grupo B bajo [ENM-001](07-reproducibilidad/enmiendas/ENM-001-cambio-entorno-ollama.md). El cierre experimental está pendiente de validación académica del Issue #27.

| Primeras cuatro sesiones | Categoría | Artefactos |
|---|---|---|
| `JS-001-QW-NEW-01-01` | Comprensión | [Evaluación](07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/evaluacion.md) · [captura](07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/manifiesto-sha256.txt) · [evidencias de evaluación](07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/manifiesto-evaluacion-sha256.txt) |
| `JAVA-001-QW-NEW-02-01` | Detección de errores | [Evaluación](07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md) · [captura](07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/manifiesto-sha256.txt) · [evidencias de evaluación](07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/manifiesto-evaluacion-sha256.txt) |
| `JS-001-QW-NEW-03-01` | Optimización | [Evaluación](07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evaluacion.md) · [captura](07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/manifiesto-sha256.txt) · [evidencias de evaluación](07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/manifiesto-evaluacion-sha256.txt) |
| `JS-001-QW-NEW-04-01` | Seguridad | [Evaluación](07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evaluacion.md) · [captura](07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/manifiesto-sha256.txt) · [evidencias de evaluación](07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/manifiesto-evaluacion-sha256.txt) |

### Ampliación JS-003

La primera sesión de comprensión está [ejecutada y evaluada](07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/evaluacion.md) (2/6). El [plan independiente](07-reproducibilidad/preparacion-JS-003/plan-evaluacion.md) y las pruebas sin red caracterizan el original y una corrección mínima del evaluador; no son resultados de Qwen.

La sesión de detección y corrección de errores de JS-003 obtuvo **4/5 (80 %)**. La propuesta literal superó los casos de pedido pagado y no pagado con `fetch` simulado. [Evaluación de JS-003-QW-NEW-06-01](07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evaluacion.md).

La sesión de optimización de JS-003 se evaluó cualitativamente. Qwen conservó el fragmento, pero los casos con `fetch` simulado rechazaron antes de alcanzar las ramas descritas. [Evaluación de JS-003-QW-NEW-07-01](07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evaluacion.md).

La sesión de seguridad de JS-003 está evaluada cualitativamente. [Evaluación de JS-003-QW-NEW-08-01](07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evaluacion.md). Las ocho sesiones del bloque inicial están ejecutadas y evaluadas. El bloque Python posterior también está completo. La trazabilidad histórica sigue abierta.

### Registros anteriores

- **JAVA-001:** la [sesión de solo código](05-resultados/JAVA-001.md#nueva-sesión-de-qwen-con-ollama) conserva prompt y respuesta; su propuesta defectuosa no es la propuesta de la sesión estructurada. El registro todavía más antiguo sigue parcial.
- **JS-001:** las [capturas históricas y la sonda de la variante local](05-resultados/JS-001-fallos-qwen.md) no identifican una de las nuevas sesiones. Las [16 pruebas registradas](05-resultados/JS-001-prueba-ollama.md) corresponden a código del evaluador, no al modelo.
- **Sin atribución confirmada:** JAVA-002, el generador CSV y la inferencia histórica del ejemplo Python. Véase el [inventario](03-codigo-pruebas/inventario-pruebas.md).

## Reproducir las comprobaciones

Para JAVA-001, la guía incluye los comandos de `javac` y `java` para el original, la propuesta y la corrección independiente, con los resultados esperados. Para JS-001, desde la raíz con Node.js `v26.13.1`:

```powershell
node --version
npm test
```

`npm test` ejecuta la suite local con módulos integrados de Node.js, sin instalar dependencias. Sus 16 pruebas verifican solo la variante independiente del evaluador: no prueban el original ni miden el desempeño de Qwen. La [guía de reproducción](<07-reproducibilidad/paso a paso.md>) enlaza las salidas observadas y explica cómo consultar el modelo y las evidencias.

Para revisar las plantillas y el arnés Python desde la raíz:

```powershell
pwsh -NoProfile -File './07-reproducibilidad/Invoke-JS001Comprension.ENM-001.ps1' -VerifyTemplates
python -I -B 07-reproducibilidad/PY-001.test.py -v
```

Los manifiestos de cada sesión permiten verificar los bytes archivados con SHA-256. Los comandos y salidas de comprobación están enlazados en los resultados comparativos. [Limitaciones](06-analisis/limitaciones.md)

## Pendientes del Issue #27

- Recuperar los materiales del registro anterior de JAVA-001 y resolver la identidad y el alcance de JAVA-002.
- Recuperar el prompt, la respuesta íntegra y la identificación de la sesión histórica de JS-001. La sonda registrada cubre la variante local y las 16 pruebas cubren la implementación del evaluador.
- `EXP-001`, `EXP-002` y `EXP-003` siguen sin correspondencia confirmada con casos o sesiones. Véase la [matriz de trazabilidad](05-resultados/matriz-trazabilidad.md).
- Confirmar con el Word o el hilo del Issue qué tres correcciones se solicitaron.
- Cotejar la estructura con el Word y publicar, previa autorización, los artefactos y capturas revisados que todavía están locales.

Las verificaciones cubren casos concretos. Los parámetros efectivos de inferencia, la cobertura de entradas y la procedencia de algunas evidencias limitan las conclusiones sobre el modelo. [Limitaciones](06-analisis/limitaciones.md)

## PY-001 · Comprensión de Python

PY-001 es un caso experimental nuevo basado en un artefacto histórico. La documentación local carece de una inferencia histórica recuperada. Su primera sesión, `PY-001-QW-NEW-09-01`, obtuvo **2/6 (33,33 %)**. [Informe del caso](05-resultados/PY-001.md).

Consulta el [catálogo de nomenclatura experimental](03-codigo-pruebas/catalogo-nomenclatura.md).

Las exportaciones de Lukas aportan evidencia primaria para OA-01, que sigue pendiente de cotejo académico. [Resultados de SonarQube](06-analisis/resultados-sonarqube-lukas.md) · [Comparación metodológica](06-analisis/relacion-llm-sonarqube.md)
