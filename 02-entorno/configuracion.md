# Configuración del entorno de inferencia

## Sistema y hardware

- **Sistema operativo:** Windows 10 IoT Enterprise LTSC 2021.
- **Versión:** 21H2.
- **Procesador:** AMD Ryzen 5 4600G.
- **Gráficos integrados:** AMD Radeon Vega 7.
- **Memoria RAM:** 16 GB DDR4.
- **GPU dedicada:** No dispone de tarjeta gráfica dedicada.
- **Tipo de ejecución previsto:** Local.

> **Pendiente:** adjuntar o registrar evidencia de las especificaciones del sistema y del hardware.

La [captura 3](<evidencias/Pantallazo 3.png>) muestra la compilación `10.0.26300.9974`, distinta de la configuración declarada. Sigue pendiente confirmar el equipo y el sistema de cada registro.

## Motor de inferencia

- **Herramienta:** Ollama.
- **Versión reportada:** 0.40.16.

La identificación y las características técnicas del modelo se documentan en [`01-modelo/seleccion-modelo.md`](../01-modelo/seleccion-modelo.md).

> **Pendiente:** conservar la salida de versión y confirmar qué componente reporta esa versión en el entorno utilizado.

## Herramientas y versiones observadas

| Herramienta | Evidencia |
|---|---|
| Ollama `0.40.16` | Versión visible en el instalador y en el menú de terminal. La transcripción JAVA-001 identifica el comando y la etiqueta del modelo. |
| Qwen Code `v0.27.3` | Interfaz visible en las capturas de instalación. La sesión correspondiente a las capturas actuales de JS-001 sigue sin identificar. |
| OpenJDK Temurin `25.0.5.1+2` LTS y `javac 25.0.5.1` | Salidas de `java -version` y `javac -version` registradas para JAVA-001. |
| Node.js `v26.13.1` | Versión visible durante la instalación de Qwen Code y confirmada en las pruebas de la versión final de JS-001. |

[Capturas de instalación](instalacion.md) · [Registro JAVA-001](../05-resultados/JAVA-001.md) · [Registro JS-001](../05-resultados/JS-001-prueba-ollama.md)

## Comandos ejecutados y registrados

Consulta de la versión de Ollama:

```powershell
ollama --version
```

El cliente reportó la versión 0.40.16. Durante la primera consulta se mostró un aviso indicando que no podía conectarse a una instancia en ejecución. La ejecución del modelo no queda confirmada por este resultado.

Consulta de las características del modelo:

```powershell
ollama show qwen3.5:4b
```

El registro reportó 4.2B parámetros y la ficha recoge los metadatos declarados. Las salidas completas de estas dos consultas siguen pendientes de archivar. [Ficha del modelo](../01-modelo/seleccion-modelo.md)

## Comandos pendientes de registrar

Consultar los modelos instalados:

```powershell
ollama list
```

> **Pendiente:** registrar si se ejecutó este comando y conservar su salida.

## Ejecución del modelo

Comando para iniciar el modelo:

```powershell
ollama run qwen3.5:4b
```

La [transcripción íntegra de la nueva sesión JAVA-001](../05-resultados/respuestas-originales/JAVA-001-transcripcion-ollama-qwen3.5-4b.txt) registra el comando, el código enviado y la respuesta. El [informe JAVA-001](../05-resultados/JAVA-001.md#nueva-sesión-de-qwen-con-ollama) conserva el SHA-256 y los resultados de compilación y ejecución. Siguen pendientes los parámetros efectivos de generación y el registro íntegro de las demás sesiones, incluida la identificación de la sesión mostrada en las capturas de JS-001.

## Parámetros de generación y contexto

La salida registrada de `ollama show` muestra los siguientes valores para el modelo:

| Parámetro | Valor mostrado |
|---|---:|
| Temperature | 1 |
| Top K | 20 |
| Top P | 0.95 |
| Presence penalty | 1.5 |

Estos valores describen lo mostrado por Ollama al consultar el modelo; no confirman los valores efectivos usados durante las pruebas.

- **Parámetros efectivos utilizados:** pendiente de verificar.
- **Contexto efectivo utilizado:** pendiente de verificar.

La longitud de contexto anunciada por el modelo se especifica en [`01-modelo/seleccion-modelo.md`](../01-modelo/seleccion-modelo.md).
