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