# Resultados del análisis estático de Lukas con SonarQube Cloud

## Objetivo y procedencia

El estudio caracteriza la seguridad, fiabilidad, mantenibilidad y duplicación del proyecto `fastapi-crudrouter` mediante análisis estático. Lukas declara la versión 0.8.6 y el commit `9a28ef4b104177d5b57c2d9f0d0c4cb237028f29`. La versión figura en la configuración entregada. El objeto Git del commit no está disponible localmente y la evidencia carece de un registro que vincule esa revisión con la corrida exportada. [Memoria original](../evidencia_t_cnica_y_reproducibilidad_sonarqube_cloud.md)

## Metodología, herramientas y comandos documentados

La memoria describe el uso de `cmd.exe`, SonarScanner, `curl.exe` y Python. La configuración de ejemplo usa `fastapi-crudrouter-eval`, `sonar.sources=fastapi_crudrouter`, UTF-8, Python objetivo 3.9, 3.10 y 3.11, y `sonar.exclusions=**/tests/**,**/venv/**,**/.venv/**`. [Configuración original](../reportes_sonarqube/reportes_sonarqube/1.sonar-project.properties)

Los siguientes comandos constan en la memoria de Lukas. Su transcripción documenta el procedimiento y mantiene las claves tal como fueron entregadas.

```cmd
set SONAR_TOKEN=TU_TOKEN_NUEVO
sonar-scanner -Dsonar.organization="lukaspardo" -Dsonar.projectKey="fastapi-crudrouter-eval" -Dsonar.sources="fastapi_crudrouter" -Dsonar.host.url="https://sonarcloud.io" -Dsonar.token="%SONAR_TOKEN%"
curl.exe -s -u "%SONAR_TOKEN%:" "https://sonarcloud.io/api/measures/component?componentKey=lukaspardo_fastapi-crudrouter&metricKeys=bugs,vulnerabilities,code_smells,coverage,duplicated_lines_density,security_rating,reliability_rating,sqale_rating" -o metricas_originales.json
curl.exe -s -u "%SONAR_TOKEN%:" "https://sonarcloud.io/api/issues/search?componentKeys=lukaspardo_fastapi-crudrouter&ps=500" -o incidencias_originales.json
curl.exe -s -u "%SONAR_TOKEN%:" "https://sonarcloud.io/api/measures/component_tree?component=lukaspardo_fastapi-crudrouter&metricKeys=duplicated_lines_density,duplicated_lines,duplicated_blocks,duplicated_files&qualifiers=FIL&ps=500" -o duplicaciones_originales.json
curl.exe -s -u "%SONAR_TOKEN%:" "https://sonarcloud.io/api/projects/search?organization=lukaspardo"
python generar_reporte.py
python -c "import json; d=json.load(open('duplicaciones_originales.json', encoding='utf-8-sig')); [print(c['path'], {m['metric']: m['value'] for m in c['measures']}) for c in d.get('components', []) if any(m['value'] not in ('0', '0.0') for m in c.get('measures', []))]"
set SONAR_TOKEN=
```

La memoria también documenta un comando Python de una línea para listar los archivos con duplicación. El generador entregado escribe las siete medidas desde datos incorporados en el propio script. El CSV coincide en clave y valores con el JSON de métricas y constituye un resumen derivado. [Procedimiento completo](../evidencia_t_cnica_y_reproducibilidad_sonarqube_cloud.md) · [Script original](../reportes_sonarqube/reportes_sonarqube/2.generar_reporte.py) · [CSV original](../reportes_sonarqube/reportes_sonarqube/3.reporte_sonar_fastapi.csv)

## Inventario de evidencias recibidas

Las rutas de la tabla parten de la raíz. Las seis entradas de archivo del ZIP coinciden byte a byte con los seis archivos sueltos según sus SHA-256. Se conservaron ambas copias en sus ubicaciones originales. [Manifiesto de originales](../07-reproducibilidad/manifiesto-sonarqube-originales-sha256.txt)

| Ruta original | Contenido | Tamaño (bytes) | SHA-256 |
| --- | --- | ---: | --- |
| [evidencia_t_cnica_y_reproducibilidad_sonarqube_cloud.md](../evidencia_t_cnica_y_reproducibilidad_sonarqube_cloud.md) | Memoria técnica | 11534 | `339048d6c1a3eb606489d5dc89fd82be0d1e9a1fde3f32451041efa2f9a3c76b` |
| [reportes_sonarqube.zip](../reportes_sonarqube.zip) | Archivo comprimido recibido | 7853 | `9eae1fa34feda1464549f24d67349f7f7752a4fc13ac4d706b1ba5eb0a4642b6` |
| [reportes_sonarqube/reportes_sonarqube/1.sonar-project.properties](../reportes_sonarqube/reportes_sonarqube/1.sonar-project.properties) | Configuración de ejemplo | 352 | `def98a09dcd947ae1edf23f4328db7e84002e1c936aa247fac6f176b1a1b4de1` |
| [reportes_sonarqube/reportes_sonarqube/2.generar_reporte.py](../reportes_sonarqube/reportes_sonarqube/2.generar_reporte.py) | Generador auxiliar de CSV | 1904 | `21eb183a0bc6d41b77f366c535042166fdac1b9cbd1ac1628c22ad69d9e92623` |
| [reportes_sonarqube/reportes_sonarqube/3.reporte_sonar_fastapi.csv](../reportes_sonarqube/reportes_sonarqube/3.reporte_sonar_fastapi.csv) | Resumen derivado | 518 | `8e27b92b47e72b12a75fa69a4f852b929b1d6a9a7b6a01c2ed18768d4807ec43` |
| [reportes_sonarqube/reportes_sonarqube/4.metricas_originales.json](../reportes_sonarqube/reportes_sonarqube/4.metricas_originales.json) | Métricas generales | 1910 | `c943f1986681a925657eb54b892bd342069aee08b94e7b0f786e2a5bd106994d` |
| [reportes_sonarqube/reportes_sonarqube/5.incidencias_originales.json](../reportes_sonarqube/reportes_sonarqube/5.incidencias_originales.json) | Detalle de incidencias | 37547 | `f735d6a22a417f37a4e78636e34ca7013a7aa324b52ade42a94a1d882ffaf55e` |
| [reportes_sonarqube/reportes_sonarqube/6.duplicaciones_originales.json](../reportes_sonarqube/reportes_sonarqube/6.duplicaciones_originales.json) | Componentes y duplicación | 45123 | `ad74bdf28673ed30e93539248043cf771aed829a010ef5a91aed33bf024fa18d` |

## Resultados exportados

El árbol de `lukaspardo_fastapi-crudrouter` contiene 58 componentes de archivo. Su distribución es 12 en `fastapi_crudrouter/`, 31 en `tests/`, 7 en `.github/`, 7 en `docs/` y `setup.py`. Por extensión incluye 45 Python, 7 YAML, 2 JavaScript, 2 CSS, 1 HTML y 1 JSON. [Árbol exportado](../reportes_sonarqube/reportes_sonarqube/6.duplicaciones_originales.json)

Las 25 incidencias figuran como `OPEN`. El JSON de métricas concilia 17 vulnerabilidades reportadas, 2 bugs y 6 code smells, con `security_rating=3.0`, `reliability_rating=3.0` y `sqale_rating=1.0`. Las vulnerabilidades son alertas estáticas del analizador. Su explotabilidad e impacto funcional carecen de verificación en el conjunto recibido. [Métricas](../reportes_sonarqube/reportes_sonarqube/4.metricas_originales.json) · [Incidencias](../reportes_sonarqube/reportes_sonarqube/5.incidencias_originales.json)

| Tipo exportado | Regla | Severidad | Cantidad | Archivos y motivo |
| --- | --- | --- | ---: | --- |
| `VULNERABILITY` | `githubactions:S8541` | `MAJOR` | 8 | Dos en cada uno de los cuatro workflows indicados abajo. Instalación de paquetes sin restricción a binarios |
| `VULNERABILITY` | `githubactions:S8544` | `MAJOR` | 8 | Dos en cada workflow. Dependencias con versiones resueltas sin bloqueo |
| `VULNERABILITY` | `githubactions:S7637` | `MAJOR` | 1 | `.github/workflows/lint.yml`. Dependencia sin fijar a un SHA completo |
| `BUG` | `javascript:S1848` | `MAJOR` | 1 | `docs/en/docs/js/termy.js`. Instancia sin uso |
| `BUG` | `javascript:S9383` | `MAJOR` | 1 | `docs/en/docs/js/termynal.js`. Manejo de promesa |
| `CODE_SMELL` | `javascript:S2703` | `BLOCKER` | 1 | `docs/en/docs/js/termy.js`. Declaración implícita |
| `CODE_SMELL` | `javascript:S7773` | `MINOR` | 5 | `docs/en/docs/js/termynal.js`. Uso de `parseFloat` |

Los cuatro archivos bajo `.github/workflows/` son `pytest.yml`, `lint.yml`, `update-release-docs.yml` y `pypi-publish.yml`.

El esfuerzo de remediación exportado es de **1 012 minutos** (990 de seguridad, 10 de fiabilidad y 12 de mantenibilidad según el detalle). El JSON de incidencias registra `effortTotal=1012` y `debtTotal=1012`. El conjunto carece de una medida global `sqale_index` que permita acreditar la deuda técnica de mantenibilidad del proyecto.

La densidad de duplicación global es de **2,8 %**, según las métricas generales. La suma de los archivos da **117 líneas, 17 bloques y 6 archivos con duplicación**. [Medidas por archivo](../reportes_sonarqube/reportes_sonarqube/6.duplicaciones_originales.json)

| Archivo bajo `fastapi_crudrouter/core/` | Líneas | Bloques | Densidad |
| --- | ---: | ---: | ---: |
| `sqlalchemy.py` | 34 | 5 | 21,3 % |
| `gino_starlette.py` | 33 | 3 | 23,9 % |
| `tortoise.py` | 14 | 4 | 12,1 % |
| `mem.py` | 13 | 2 | 11,3 % |
| `databases.py` | 12 | 2 | 7,3 % |
| `ormar.py` | 11 | 1 | 7,1 % |

## Discrepancias y límites de reproducibilidad

- La configuración y el comando de escaneo usan `fastapi-crudrouter-eval`. Los reportes usan `lukaspardo_fastapi-crudrouter`. La configuración excluye pruebas y la exportación incluye 31 archivos bajo `tests/`.
- Falta vincular el commit declarado con el identificador, la fecha, la rama y la configuración efectiva de la corrida exportada. También faltan el código fuente exacto y los registros originales del escáner.
- Las versiones efectivas del escáner, del servicio y de sus analizadores, el perfil de calidad y el conjunto de reglas activas carecen de registro acreditado. Las reglas de la tabla se verifican como reglas observadas en los hallazgos.
- La consulta solicita `coverage`, pero el JSON de métricas conservado carece de ese campo. También falta el estado y las condiciones del Quality Gate.
- Faltan parches, revisiones emparejadas y un segundo análisis para acreditar un ciclo de correcciones antes y después.

La integración se basa en los artefactos locales. Los límites para contrastar este estudio con Qwen se recogen en la [comparación metodológica](relacion-llm-sonarqube.md). La [revisión de privacidad](../07-reproducibilidad/auditoria-privacidad-distribucion.md) identifica los campos que requieren revisión antes de distribuir los materiales.
