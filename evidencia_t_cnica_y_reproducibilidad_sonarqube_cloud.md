# Evidencia Técnica y Reproducibilidad — Análisis Estático con SonarQube Cloud

En este documento dejo organizada toda la evidencia técnica del análisis estático que realicé sobre **`fastapi-crudrouter`**, junto con los comandos exactos que ejecuté en `cmd.exe` (Windows), las consultas a la Web API de SonarQube Cloud y la conciliación final de los números para que cualquier compañero o evaluador pueda revisar y reproducir el proceso sin enredos.

## 1. Contexto y Alcance de la Auditoría

* **Repositorio auditado:** `fastapi-crudrouter`
* **Commit auditado:** `9a28ef4b104177d5b57c2d9f0d0c4cb237028f29`
* **Proyecto / Componente en SonarQube Cloud:** `lukaspardo_fastapi-crudrouter`
* **Versión del repositorio:** `0.8.6` (lo corregí aquí para que coincida con el commit auditado, dejando atrás referencias viejas a `v2.2.0`)
* **Organización en SonarQube Cloud:** `lukaspardo`
* **Alcance configurado vs. alcance reportado:** en `sonar-project.properties` dejé configurado `sonar.sources=fastapi_crudrouter` y excluí `**/tests/**,**/venv/**,**/.venv/**`. Sin embargo, al revisar lo que reporta el proyecto `lukaspardo_fastapi-crudrouter` en SonarQube Cloud, noté que también aparecen componentes fuera del paquete principal (como archivos de `.github/workflows/*.yml` y scripts JS en `docs/en/docs/js/*.js`), lo cual explica parte de las incidencias y métricas globales. Además, el comando de ejemplo con `sonar-scanner` usa `-Dsonar.projectKey="fastapi-crudrouter-eval"` para mostrar cómo correr un escaneo reproducible con la configuración del proyecto, mientras que los JSON originales que guardé salen de la clave `lukaspardo_fastapi-crudrouter`.

## 2. Seguridad y Saneamiento de Credenciales

* Cualquier token que usé o que llegó a verse en consola ya lo **revoqué** en SonarQube Cloud.
* Revisé todos los archivos de evidencia (`sonar-project.properties`, `generar_reporte.py`, `reporte_sonar_fastapi.csv`, `metricas_originales.json`, `incidencias_originales.json` y `duplicaciones_originales.json`) para asegurarme de que ninguno tenga tokens, contraseñas, URLs privadas ni rutas sensibles.
* Si tú o algún compañero van a reproducir esto en `cmd.exe`, cada quien debe poner su propio token de forma temporal en su consola usando `set SONAR_TOKEN=TU_TOKEN_NUEVO` y **nunca** dejarlo escrito en archivos ni subirlo a GitHub.

## 3. Archivos de Evidencia en el Repositorio

Dejé los archivos reales en el archivo .zip en el mismo orden en que los fui usando durante el proceso:

1. `sonar-project.properties`: la configuración del análisis (`sonar.projectVersion=0.8.6`, rutas y exclusiones).
2. `generar_reporte.py`: el script en Python que toma las medidas del componente y crea `reporte_sonar_fastapi.csv`.
3. `reporte_sonar_fastapi.csv`: el CSV con el resumen de métricas del proyecto.
4. `metricas_originales.json`: la respuesta original de la API con las métricas generales del componente.
5. `incidencias_originales.json`: la respuesta original de `/api/issues/search` con el detalle de las incidencias.
6. `duplicaciones_originales.json`: la respuesta original de `/api/measures/component_tree` con las métricas de duplicación por archivo.

## 4. Procedimiento Paso a Paso en `cmd.exe`

Para repetir el proceso, abre **Símbolo del sistema (`cmd.exe`)** dentro de la carpeta del proyecto y sigue estos pasos en orden:

### Paso 1: Definir el token en la sesión actual de `cmd.exe`

```cmd
set SONAR_TOKEN=TU_TOKEN_NUEVO
```

*(En `cmd.exe` se asigna con `set` sin espacios alrededor del `=` y luego se llama con `%SONAR_TOKEN%`).*

### Paso 2: Ejecutar el análisis estático con `sonar-scanner`

```cmd
sonar-scanner -Dsonar.organization="lukaspardo" -Dsonar.projectKey="fastapi-crudrouter-eval" -Dsonar.sources="fastapi_crudrouter" -Dsonar.host.url="https://sonarcloud.io" -Dsonar.token="%SONAR_TOKEN%"
```

### Paso 3: Consultar la Web API de SonarQube Cloud con `curl.exe` y guardar los JSON

Con `curl.exe` descargué directamente los reportes desde la API usando `%SONAR_TOKEN%`:

1. **Métricas generales del componente (`metricas_originales.json`):**

```cmd
curl.exe -s -u "%SONAR_TOKEN%:" "https://sonarcloud.io/api/measures/component?componentKey=lukaspardo_fastapi-crudrouter&metricKeys=bugs,vulnerabilities,code_smells,coverage,duplicated_lines_density,security_rating,reliability_rating,sqale_rating" -o metricas_originales.json
```

2. **Incidencias (`incidencias_originales.json`):**

```cmd
curl.exe -s -u "%SONAR_TOKEN%:" "https://sonarcloud.io/api/issues/search?componentKeys=lukaspardo_fastapi-crudrouter&ps=500" -o incidencias_originales.json
```

3. **Duplicaciones por archivo (`duplicaciones_originales.json`):**

```cmd
curl.exe -s -u "%SONAR_TOKEN%:" "https://sonarcloud.io/api/measures/component_tree?component=lukaspardo_fastapi-crudrouter&metricKeys=duplicated_lines_density,duplicated_lines,duplicated_blocks,duplicated_files&qualifiers=FIL&ps=500" -o duplicaciones_originales.json
```

4. **Proyectos de la organización (para verificar en `cmd.exe`):**

```cmd
curl.exe -s -u "%SONAR_TOKEN%:" "https://sonarcloud.io/api/projects/search?organization=lukaspardo"
```

### Paso 4: Generar el reporte CSV y verificar archivos con duplicación

1. **Generar `reporte_sonar_fastapi.csv`:**

```cmd
python generar_reporte.py
```

2. **Listar en `cmd.exe` los archivos con duplicación** (con este comando reviso `duplicaciones_originales.json` y muestro solo los archivos que tienen algún valor distinto de `0` o `0.0`, sin tener que revisar uno por uno los que están en cero):

```cmd
python -c "import json; d=json.load(open('duplicaciones_originales.json', encoding='utf-8-sig')); [print(c['path'], {m['metric']: m['value'] for m in c['measures']}) for c in d.get('components', []) if any(m['value'] not in ('0', '0.0') for m in c.get('measures', []))]"
```

3. **Borrar la variable `SONAR_TOKEN` de la consola al terminar:**

```cmd
set SONAR_TOKEN=
```

## 5. Conciliación de Resultados

Aquí cruzo los datos entre el CSV, los JSON originales y lo reportado para que todo quede claro y consistente:

* **Métricas resumidas (`reporte_sonar_fastapi.csv` / `metricas_originales.json`):**
  * `vulnerabilities`: `17` (`security_rating`: `3.0`)
  * `code_smells`: `6` (`sqale_rating`: `1.0`)
  * `bugs`: `2` (`reliability_rating`: `3.0`)
  * `duplicated_lines_density`: `2.8`
* **Incidencias (`incidencias_originales.json`):** en total aparecen `25` incidencias en la respuesta de la API (`17` de tipo `VULNERABILITY` en workflows de GitHub Actions, más `6` de tipo `CODE_SMELL` y `2` de tipo `BUG` en scripts JS de documentación).
* **Duplicaciones (`duplicaciones_originales.json`):** el resumen marca `2.8%` de densidad, `117` líneas duplicadas, `17` bloques duplicados y `6` archivos duplicados, todos concentrados en `fastapi_crudrouter/core/`:
  * `fastapi_crudrouter/core/sqlalchemy.py`: `5` bloques, `34` líneas (`21.3%`)
  * `fastapi_crudrouter/core/tortoise.py`: `4` bloques, `14` líneas (`12.1%`)
  * `fastapi_crudrouter/core/gino_starlette.py`: `3` bloques, `33` líneas (`23.9%`)
  * `fastapi_crudrouter/core/mem.py`: `2` bloques, `13` líneas (`11.3%`)
  * `fastapi_crudrouter/core/databases.py`: `2` bloques, `12` líneas (`7.3%`)
  * `fastapi_crudrouter/core/ormar.py`: `1` bloque, `11` líneas (`7.1%`)

## 6. Contenido de los Archivos de Evidencia (en el mismo orden)

### 6.1. `sonar-project.properties`

```properties
sonar.projectKey=fastapi-crudrouter-eval
sonar.projectName=FastAPI CRUDRouter Case Study
sonar.projectVersion=0.8.6

# Rutas del código fuente principal (excluyendo tests y entornos virtuales)
sonar.sources=fastapi_crudrouter
sonar.exclusions=**/tests/**,**/venv/**,**/.venv/**

sonar.sourceEncoding=UTF-8
sonar.python.version=3.9, 3.10, 3.11
```

### 6.2. `generar_reporte.py`

```python
import csv
import json

# JSON obtenido de la API de SonarQube Cloud
data = {
    "component": {
        "id": "AaHtCvnbU_NefFg-CuXm",
        "key": "lukaspardo_fastapi-crudrouter",
        "name": "fastapi-crudrouter",
        "qualifier": "TRK",
        "measures": [
            {"metric": "reliability_rating", "value": "3.0", "bestValue": False},
            {"metric": "bugs", "value": "2", "bestValue": False},
            {
                "metric": "duplicated_lines_density",
                "value": "2.8",
                "bestValue": False,
            },
            {"metric": "code_smells", "value": "6", "bestValue": False},
            {"metric": "security_rating", "value": "3.0", "bestValue": False},
            {"metric": "vulnerabilities", "value": "17", "bestValue": False},
            {"metric": "sqale_rating", "value": "1.0", "bestValue": True},
        ],
    }
}

# Extraer datos principales del componente
component = data["component"]
project_name = component["name"]
project_key = component["key"]

print(f"=== REPORTE DE CALIDAD: {project_name} ===")
print(f"Clave del proyecto: {project_key}\n")
print(f"{'Métrica':<30} | {'Valor':<10}")
print("-" * 45)

# Diccionario para almacenar las filas que exportaremos a CSV
rows = []

for measure in component["measures"]:
  metric = measure["metric"]
  value = measure["value"]
  print(f"{metric:<30} | {value:<10}")
  rows.append([project_name, project_key, metric, value])

# Generar archivo CSV automáticamente
csv_filename = "reporte_sonar_fastapi.csv"
with open(csv_filename, mode="w", newline="", encoding="utf-8") as file:
  writer = csv.writer(file)
  # Escribir encabezados
  writer.writerow(["Project Name", "Project Key", "Metric", "Value"])
  # Escribir las métricas
  writer.writerows(rows)

print(f"\n¡Reporte exportado con éxito a '{csv_filename}'!")
```

### 6.3. `reporte_sonar_fastapi.csv`

```csv
Project Name,Project Key,Metric,Value
fastapi-crudrouter,lukaspardo_fastapi-crudrouter,reliability_rating,3.0
fastapi-crudrouter,lukaspardo_fastapi-crudrouter,bugs,2
fastapi-crudrouter,lukaspardo_fastapi-crudrouter,duplicated_lines_density,2.8
fastapi-crudrouter,lukaspardo_fastapi-crudrouter,code_smells,6
fastapi-crudrouter,lukaspardo_fastapi-crudrouter,security_rating,3.0
fastapi-crudrouter,lukaspardo_fastapi-crudrouter,vulnerabilities,17
fastapi-crudrouter,lukaspardo_fastapi-crudrouter,sqale_rating,1.0
```

### 6.4. `metricas_originales.json`

```json
{
  "component": {
    "id": "AaHtCvnbU_NefFg-CuXm",
    "key": "lukaspardo_fastapi-crudrouter",
    "name": "fastapi-crudrouter",
    "qualifier": "TRK",
    "measures": [
      {
        "metric": "reliability_rating",
        "value": "3.0",
        "bestValue": false
      },
      {
        "metric": "bugs",
        "value": "2",
        "bestValue": false
      },
      {
        "metric": "duplicated_lines_density",
        "value": "2.8",
        "bestValue": false
      },
      {
        "metric": "code_smells",
        "value": "6",
        "bestValue": false
      },
      {
        "metric": "security_rating",
        "value": "3.0",
        "bestValue": false
      },
      {
        "metric": "vulnerabilities",
        "value": "17",
        "bestValue": false
      },
      {
        "metric": "sqale_rating",
        "value": "1.0",
        "bestValue": true
      }
    ]
  }
}
```

### 6.5. `incidencias_originales.json` y `duplicaciones_originales.json`

Los archivos completos `incidencias_originales.json` (`total: 25` incidencias) y `duplicaciones_originales.json` (`total: 58` componentes) están disponibles como archivos `.json` verificables en el .zip de evidencias junto con los otros archivos del proceso.