# Evaluaciones documentadas

## JAVA-001

El informe del caso, las observaciones humanas, las puntuaciones orientativas, la propuesta de referencia y las limitaciones se documentan en [`../05-resultados/JAVA-001.md`](../05-resultados/JAVA-001.md).

Las [puntuaciones del registro anterior](../05-resultados/evaluaciones.csv) son valoraciones humanas orientativas. La [nueva sesión](../05-resultados/JAVA-001.md#nueva-sesión-de-qwen-con-ollama) aporta resultados distintos y verificables:

| Aspecto | Resultado |
|---|---|
| Diagnóstico del modelo | Qwen afirmó que el original no compilaría. El original compiló con advertencia `[static]` y su ejecución imprimió la descripción del formateador. |
| Propuesta del modelo | Falló en compilación con `cannot find symbol` por la diferencia entre `fechaEspecífica` y `fechaEspecifica`. |
| Corrección independiente | Compiló y ejecutó con código `0` y produjo la fecha fija `20-11-2026`. |

### Sesión estructurada JAVA-001-QW-NEW-02-01

**3/5 (60 %)**: detección 1/3 y corrección funcional 2/2. El original archivado compiló con una advertencia `[static]` y no produjo la fecha esperada. La propuesta literal compiló sin advertencias y pasó las dos fechas con espacios. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md). No se atribuye el cambio de resultado al prompt: las opciones de la sesión anterior de solo código no están acreditadas.

## JS-001

El [informe inicial](../05-resultados/JS-001.md) conserva la evaluación cualitativa. Las [capturas y hallazgos reconciliados](../05-resultados/JS-001-fallos-qwen.md) muestran una afirmación sobre comillas incompatible con el original del repositorio. Con el prompt literal pendiente, queda abierta la causa de la discrepancia. La afirmación de mitigación de inyección carece de una comprobación experimental.

La sonda de Node.js observó que la variante local acepta `Infinity` y mezcla retornos `null` y `undefined`. La versión final del evaluador obtuvo **16 pruebas aprobadas, 0 fallidas y código `0`**. No se asignó puntuación a la sesión histórica de JS-001. [Registro de ejecución](../05-resultados/JS-001-prueba-ollama.md)

La sesión nueva `JS-001-QW-NEW-01-01` obtuvo **3/6** en comprensión: acertó el orden y las dos ramas de rechazo en las explicaciones, pero confundió la llamada nominal con un nombre vacío. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-01-01/evaluacion.md). El resultado no corresponde a la suite del evaluador.

### JS-001-QW-NEW-03-01 — Optimización

Qwen recomendó conservar el original: justificó mantener las guardas separadas y no alegó mejoras de rendimiento, pero omitió la tabla de equivalencia solicitada. No propuso código nuevo. Las pruebas del evaluador acreditan solo el original; valoración cualitativa sin puntuación. Criterios: beneficio concreto, claridad y equivalencia observable. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-03-01/evaluacion.md).

### JS-001-QW-NEW-04-01 — Seguridad

Qwen identificó límites de las guardas y los campos registrados, pero omitió el análisis de validación de correo y no fundamentó las severidades ni la garantía de entrega centralizada. Las pruebas locales acreditan el comportamiento del original, no vulnerabilidades de un despliegue. Evaluación cualitativa sin puntuación. Se distinguen calidad de datos, datos registrados y riesgos condicionados al entorno. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-001-QW-NEW-04-01/evaluacion.md).

## JS-003 — Comprensión

**2/6 (33,33 %)**: reconoce que `fetch` se invoca y devuelve una promesa, pero atribuye al original el flujo de una variante que solo espera `fetch`. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-05-01/evaluacion.md). El `TypeError` del original y la rama incorrecta de la variante parcial se comprobaron con un doble local; no son resultados de ejecución del modelo.

## JS-003 · detección y corrección de errores

**4/5 (80 %).** La propuesta incorpora ambos `await` y supera los dos casos nominales. La explicación mezcla defectos funcionales con robustez e incluye un `try/catch` redundante en la corrección mínima. Las ocho comprobaciones complementarias caracterizan el comportamiento con datos simulados. Véase la [evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-06-01/evaluacion.md) de `JS-003-QW-NEW-06-01`.

## Optimización — JS-003-QW-NEW-07-01

Qwen recomendó conservar el original y reprodujo su código con finales LF. La decisión preserva el rechazo observado. Su explicación atribuye al original retornos que sus ejemplos solo imprimen. [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-07-01/evaluacion.md).

## Seguridad — JS-003-QW-NEW-08-01

Qwen identificó controles de entrada y esquema ausentes y pidió contexto del backend. Omitió el fallo de asincronía que impide alcanzar el parseo y las ramas de negocio. [Evaluación independiente](../07-reproducibilidad/sesiones/JS-003-QW-NEW-08-01/evaluacion.md).

Las ocho sesiones del bloque inicial están ejecutadas y evaluadas. Queda por definir el alcance experimental de Python y resolver la trazabilidad histórica.

## PY-001 · Comprensión

**2/6 (33,33 %).** Identificó la entrada, el destino y el flujo inferido, pero omitió el rechazo sintáctico y atribuyó al original la ejecución de una consulta. PY-001 es un caso experimental nuevo basado en un artefacto histórico. La documentación local carece de una inferencia histórica recuperada. [Evaluación independiente](../07-reproducibilidad/sesiones/PY-001-QW-NEW-09-01/evaluacion.md).
