# Instalación observada de Ollama y Qwen Code

Las capturas documentan el flujo observado en Windows. La secuencia permite identificar las pantallas y versiones visibles.

| Paso observado | Evidencia |
|---|---|
| Se abrió el instalador de Ollama `0.40.16` y se inició la extracción de archivos. | [Captura 1](<evidencias/Pantallazo 1.png>) |
| La interfaz de Ollama presentó la opción de continuar con uso local. | [Captura 2](<evidencias/Pantallazo 2.png>) |
| Se invocó `ollama` sin argumentos. El menú de terminal mostró la versión `0.40.16`. | [Captura 3](<evidencias/Pantallazo 3.png>) |
| El menú ofreció instalar Qwen Code. La salida posterior mostró Node.js `v26.13.1` ya presente y confirmó la instalación de Qwen Code. | [Captura 4](<evidencias/Pantallazo 4.png>) · [Captura 5](<evidencias/Pantallazo 5.png>) |
| La interfaz ofreció descargar `qwen3.5:4b`. Después, Qwen Code `v0.27.3` mostró ese modelo con Ollama. | [Captura 6](<evidencias/Pantallazo 6.png>) · [Captura 7](<evidencias/Pantallazo 7.png>) |

La compilación de Windows visible en la captura 3 es `10.0.26300.9974`. La [configuración reportada](configuracion.md) identifica Windows 10 IoT Enterprise LTSC 2021 21H2. Queda pendiente confirmar el equipo y el sistema de cada registro.

Las capturas de instalación muestran la opción de descarga y la selección del modelo. El [registro de JS-001](../05-resultados/JS-001-prueba-ollama.md) enlaza las capturas posteriores del análisis visible y describe qué datos de la sesión siguen pendientes.

## Herramientas usadas en las verificaciones

- La [nueva sesión de JAVA-001](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt) registra `ollama run qwen3.5:4b` en terminal. La transcripción documenta esa sesión concreta.
- El [informe JAVA-001](../05-resultados/JAVA-001.md) registra OpenJDK Temurin `25.0.5.1+2` LTS y `javac 25.0.5.1`. La evidencia disponible acredita su uso y versión.
- El [registro de JS-001](../05-resultados/JS-001-prueba-ollama.md) confirma Node.js `v26.13.1` mediante `node --version` y la salida de las pruebas de la versión final del evaluador.

La [configuración del entorno](configuracion.md) distingue las consultas ejecutadas, las salidas pendientes de recuperar y las comprobaciones todavía sin registrar.
