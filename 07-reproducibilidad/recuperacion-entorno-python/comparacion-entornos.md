# Recuperación del entorno de evaluación Python

El bloqueo anterior se relacionaba con la ausencia de un intérprete instalado en el equipo actual. El usuario instaló Python y reportó nueve pruebas aprobadas en 0.137 s. Codex comprobó directamente el intérprete y repitió las pruebas con captura independiente.

| Componente | Entorno histórico | Entorno actual |
| --- | --- | --- |
| Python | 3.14.10 | 3.15.2 |
| SQLite | 3.50.4 | 3.53.4 |
| Unidad del proyecto | D: | E: |

El intérprete actual es AMD64. El comando, la ruta absoluta, las salidas, el tiempo y cada resultado de la repetición constan en [comandos.json](comandos.json).

La ejecución independiente produjo **9/9 pruebas aprobadas**, con código de salida 0. El alcance de la comparación se limita al arnés sellado de PY-001 y sus datos sintéticos. Estas pruebas no establecen equivalencia general de Python ni de SQLite entre versiones.

El proyecto conserva las evidencias anteriores. Las rutas absolutas D: registradas en comandos históricos identifican la ubicación anterior y se conservaron. Las 186 entradas de los 22 manifiestos se resolvieron desde el directorio de cada manifiesto en E: y coincidieron. Se confirmaron 15 registros en el CSV, nueve sesiones ejecutadas y evaluadas, 2/6 como puntuación definitiva de QW-NEW-09 y el índice de Git vacío.

Python y SQLite pertenecen al entorno de evaluación. Ollama y el modelo local pertenecen al entorno de inferencia y se verifican por separado. Los metadatos históricos se conservaron.

La consulta de metadatos a http://127.0.0.1:11434/api/version devolvi? Ollama 0.40.19. QW-NEW-09 registr? 0.40.18 para el servidor y esa es la versi?n exigida por el protocolo. La discrepancia detuvo la preparaci?n de QW-NEW-10 antes de generar archivos de sesi?n o ejecutar inferencias.
