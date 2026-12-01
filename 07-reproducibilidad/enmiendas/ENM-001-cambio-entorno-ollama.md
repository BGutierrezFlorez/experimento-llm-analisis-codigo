# ENM-001 · Cambio de versión de Ollama

**Fecha efectiva:** 27 de noviembre de 2026 (America/Bogota).

La actualización instalada a Ollama 0.40.19 bloqueó la preparación con el ejecutor sellado, que exigía 0.40.18. La enmienda autoriza la nueva versión del cliente y del servidor para las tres plantillas pendientes.

| Grupo | Sesiones | Ollama |
| --- | --- | --- |
| A | QW-NEW-01 a QW-NEW-09 | 0.40.18 |
| B | QW-NEW-10 a QW-NEW-12 | 0.40.19 |

El grupo B amplía el experimento. Conserva el modelo qwen3.5:4b, arquitectura qwen35, 4 205 751 296 parámetros, cuantización Q4_K_M y digest `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`.

Se mantienen `stream=false`, `think=false`, `seed=27`, `temperature=0`, `top_k=20`, `top_p=0.95`, `num_ctx=8192` y `num_predict=3072`. Las marcas de modificación del modelo y el orden de las directivas de parámetros del Modelfile difieren. Las directivas, sus valores y los componentes identificados por huella coinciden.

La evaluación migró de Python 3.14.10 y SQLite 3.50.4 a Python 3.15.2 y SQLite 3.53.4. El repositorio pasó de D: a E:. Las nueve pruebas sintéticas de PY-001 pasaron en el entorno recuperado. Los metadatos previos conservan sus rutas y versiones.

La identidad del modelo y de la solicitud permite controlar esas variables, pero no demuestra equivalencia de motores. El motor puede afectar la salida o los tiempos aun con los mismos parámetros. Las plantillas también son distintas entre sesiones y la recuperación del entorno añade una variación de evaluación. Una diferencia de rendimiento o puntuación no puede atribuirse exclusivamente a la actualización. La auditoría fue local y se limitó a metadatos, componentes y preparación, sin inferencias.

El ejecutor original se conserva. [La revisión ENM-001](../Invoke-JS001Comprension.ENM-001.ps1) aplica la versión por plantilla en preparación y ejecución. [La evidencia de transición](../transicion-ollama-04019/comparacion-entornos.md) registra la auditoría y las comprobaciones.
