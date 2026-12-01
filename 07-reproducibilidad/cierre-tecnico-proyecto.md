# Cierre técnico del proyecto · Issue #27

**Fecha de corte:** 28 de noviembre de 2026, Bogotá.

## 1. Resumen ejecutivo

Se cierran las comprobaciones técnicas previstas y documentadas para las doce sesiones de Qwen y la validación independiente. Se verificaron **342 de 342 entradas SHA-256 en 32 manifiestos**, 18 registros CSV y doce expedientes completos. El núcleo ampliado de 31 archivos acredita la verificación de plantillas. Las pruebas de código y las dos fechas Java tienen registros de aislamiento propios. El paquete académico sigue pendiente de selección, autorización y validación como conjunto. Los estados de la matriz académica siguen vigentes.

## 2. Alcance

El estudio cubre JAVA-001, JS-001, JS-003 y PY-001 en comprensión, detección y corrección, optimización o seguridad, según la sesión. La revisión de cierre cotejó expedientes, huellas y registros existentes. La ruta E: indicada en el encargo no estaba disponible. Se usó la copia de trabajo en D: tras verificar el corpus esperado. [Diseño y resultados comparativos](../06-analisis/resultados-comparativos.md) · [CSV](../05-resultados/evaluaciones.csv)

## 3. Resultados de las doce sesiones

| Sesión | Categoría | Resultado archivado |
|---|---|---|
| [QW-NEW-01](sesiones/JS-001-QW-NEW-01-01/evaluacion.md) | Comprensión | **3/6**. Reconoció parte de la interfaz y la validación, con errores al describir el flujo. |
| [QW-NEW-02](sesiones/JAVA-001-QW-NEW-02-01/evaluacion.md) | Detección de errores | **3/5**. Diagnóstico parcial. La propuesta compiló y produjo las dos fechas nominales. |
| [QW-NEW-03](sesiones/JS-001-QW-NEW-03-01/evaluacion.md) | Optimización | Cualitativa. Decisión razonable de conservar el original. Faltaron la tabla y las comprobaciones exigidas. |
| [QW-NEW-04](sesiones/JS-001-QW-NEW-04-01/evaluacion.md) | Seguridad | Cualitativa. Señaló validaciones débiles. Las recomendaciones y su impacto requieren contexto. |
| [QW-NEW-05](sesiones/JS-003-QW-NEW-05-01/evaluacion.md) | Comprensión | **2/6**. Reconoció la promesa, pero atribuyó al original el flujo posterior al fallo. |
| [QW-NEW-06](sesiones/JS-003-QW-NEW-06-01/evaluacion.md) | Detección y corrección | **4/5**. Ambos casos nominales pasaron. La separación entre corrección y robustez fue insuficiente. |
| [QW-NEW-07](sesiones/JS-003-QW-NEW-07-01/evaluacion.md) | Optimización | Cualitativa. Conservó el rechazo observable. Sus ejemplos imprimieron valores de ramas aisladas. |
| [QW-NEW-08](sesiones/JS-003-QW-NEW-08-01/evaluacion.md) | Seguridad | Cualitativa. Identificó validaciones ausentes y omitió el fallo asíncrono inicial. |
| [QW-NEW-09](sesiones/PY-001-QW-NEW-09-01/evaluacion.md) | Comprensión | **2/6**. Identificó entrada y flujo inferido. Omitió el rechazo sintáctico. |
| [QW-NEW-10](sesiones/PY-001-QW-NEW-10-01/evaluacion.md) | Detección y corrección | **5/6**. La función pasó los casos puntuables de búsqueda. Omitió diagnosticar el error sintáctico y su propia suite tuvo un fallo. |
| [QW-NEW-11](sesiones/PY-001-QW-NEW-11-01/evaluacion.md) | Optimización | Cualitativa. Pasó búsquedas sintéticas. Cambió el tratamiento de errores y describió incorrectamente el cierre de recursos. |
| [QW-NEW-12](sesiones/PY-001-QW-NEW-12-01/evaluacion.md) | Seguridad | Cualitativa. Reconoció la concatenación, omitió su falta de alcanzabilidad y excedió el alcance defensivo. |

## 4. Validación independiente

| Clase | Resultado y alcance |
|---|---|
| Pruebas exitosas | JS-001, **16** aprobadas sobre la implementación del evaluador. JS-003, **18** aprobadas, **0** fallidas y **3 TODO**. PY-001, **9** aprobadas sobre original y referencia sintética. |
| Fallos esperados del original | Java compila con advertencia y muestra la descripción del formateador en el caso archivado. JS-003 rechaza con `TypeError` antes de parsear. PY-001 se rechaza al analizar la sintaxis. |
| Fallos del modelo | La propuesta Java histórica de solo código falla por un identificador no definido. En la suite literal de QW-NEW-10, dos casos pasaron, el tercero falló y el cuarto quedó sin alcanzar. Esa suite consultaba SQLite directamente. |
| Correcciones independientes | Los arneses, variantes de referencia de JS/Python y correcciones Java del evaluador tienen procedencia propia. QW-NEW-02 es una propuesta de Qwen. En aislamiento produjo `20-11-2026` y, en el complemento, `05-03-2031` sobre la copia temporal con el segundo literal. |
| Incidencias de entorno | La copia de 22 archivos carecía de un prompt necesario. La ampliación a 31 permitió verificar doce plantillas y cotejar nueve prompts. Los fallos iniciales al escribir `.class` quedaron registrados y los reintentos autorizados completaron los casos. |
| Pendientes y TODO | Los tres TODO de JS-003 corresponden a políticas sin aprobar. El bloque de referencia histórica Java y la rama de fecha inválida siguen sin ejecución acreditada. Sus estados quedan documentados fuera de las comprobaciones nominales cerradas. |

[Validación del núcleo](validacion-nucleo-reproducible.md) · [Complemento de la segunda fecha](evidencias-validacion-nucleo/qw-new-02-segunda-fecha/cierre.md) · [Resultados de JS-001](../05-resultados/JS-001-prueba-ollama.md) · [Resultados de PY-001](../05-resultados/PY-001.md)

## 5. Integridad experimental

| Conjunto | Manifiestos | Entradas verificadas |
|---|---:|---:|
| Experimental original | 30 | 266 |
| [Validación independiente](evidencias-validacion-nucleo/manifiesto-validacion-nucleo-sha256.txt) | 1 | 62 |
| [Complemento Java](evidencias-validacion-nucleo/qw-new-02-segunda-fecha/manifiesto-complementario-sha256.txt) | 1 | 14 |
| **Total** | **32** | **342** |

Las cifras cuentan entradas de manifiesto. El catálogo enumera **47 archivos de código**, **34** con protección directa. El CSV contiene **18 filas**, seis históricas y doce experimentales. Las doce sesiones tienen evaluación, respuesta y registro HTTP 200 con `done=true` y `stop`. Los doce prompts coinciden con el campo de la solicitud archivada. El cotejo de **nueve prompts** corresponde a otro procedimiento, la reconstrucción con el ejecutor en el núcleo de 31 archivos. El área de preparación de Git estaba vacía. [Catálogo](../03-codigo-pruebas/catalogo-nomenclatura.md) · [Inventario de 31 archivos](evidencias-validacion-nucleo/huellas-revalidacion-plantillas-31.json)

## 6. Correcciones académicas

Se conservan los estados de la [matriz del Issue #27](cumplimiento-issue-27.md). R01–R08 provienen de una transcripción de trabajo pendiente de cotejo primario.

| Requisito | Estado vigente | Evidencias y trabajo acreditado | Pendiente, responsable y acción |
|---|---|---|---|
| R01 · Prompts utilizados | Parcialmente cumplido | Doce entradas archivadas, solicitudes cotejadas y procedencia diferenciada en los [catálogos](../04-prompts/prompts-qwen.md). | Deivy debe aportar los prompts históricos y su contexto de envío. Cotejar el literal con el Word o hilo del evaluador. |
| R02 · Trazabilidad por experimento | Parcialmente cumplido | Originales, modelos, respuestas y variantes asociados a las [sesiones nuevas](../05-resultados/matriz-trazabilidad.md). | Deivy debe facilitar el mapa histórico, revisiones y autoría. Vincular con artefactos primarios y registrar cuándo no hubo corrección. |
| R03 · Comandos y resultados EXP | No verificable | Búsqueda local y trazabilidad disponibles. EXP-001 a EXP-003 carecen de asignación acreditada. | Deivy debe aportar el nexo explícito y los comandos, salidas, fechas y retornos por ID, o constancia de que una prueba no se ejecutó. |
| R04 · Rutas faltantes | Parcialmente cumplido | 158 vínculos comprobados en la auditoría previa, ruta Java restaurada y diferencia de capitalización documentada para QW-NEW-06. | Deivy debe recuperar la lista exacta del evaluador. Resolver las rutas históricas y trasladar el ajuste de capitalización a la entrega autorizada. |
| R05 · Diferencias entre modelos | Parcialmente cumplido | Metadatos nuevos y [ENM-001](enmiendas/ENM-001-cambio-entorno-ollama.md) documentan continuidad del modelo y cambio de motor. | Deivy debe aportar metadatos históricos y el alcance de la comparación solicitada. Cotejar etiqueta, versión, digest y parámetros cuando consten. |
| R06 · Correcciones fallidas | Parcialmente cumplido | Registrados el fallo Java histórico, los casos nominales estructurados y el fallo de la suite Python de Qwen. | Deivy debe recuperar las tres correcciones exactas y sus respuestas originales. Contrastar la lista con las evaluaciones existentes. |
| R07 · Pruebas sin ejecutar o sin evidencia | Cumplido | La matriz distingue pruebas ejecutadas, fallidas, propuestas, pendientes y resultados del evaluador en el corpus local. | Deivy debe aportar la fuente académica para cotejar cobertura. Incorporar constancias históricas si se recuperan. |
| R08 · Paquete reproducible | Pendiente | Guías, arneses, manifiestos y núcleo con pruebas aisladas documentados. | Deivy y los titulares autorizan alcance, destinatarios y materiales. Aprobar la lista, cerrar privacidad y licencias y validar la copia de entrega autorizada. |
| OA-01 · SonarQube | Pendiente de cotejo académico, con avance documental | Exportaciones conciliadas, configuración de ejemplo y límites de reproducibilidad documentados. | Cotejar la fuente del evaluador y acreditar revisión, fuentes y configuración de la corrida exportada. [Resultados de Lukas](../06-analisis/resultados-sonarqube-lukas.md) |

## 7. Relación con SonarQube

La evidencia recibida de Lukas permite identificar los archivos reportados, las reglas observadas y las cifras de calidad del proyecto `fastapi-crudrouter`. Las claves y el alcance de la configuración de ejemplo y de la exportación difieren. Los corpus distintos permiten comparar metodologías y plantear un flujo futuro de explicación, revisión, pruebas y reanálisis. [Resultados de Lukas](../06-analisis/resultados-sonarqube-lukas.md) · [Matriz metodológica](../06-analisis/relacion-llm-sonarqube.md)

## 8. Limitaciones

- Las rúbricas son específicas por caso. Las valoraciones cualitativas y las puntuaciones de máximos diferentes no constituyen una escala común.
- No hay repeticiones controladas. QW-NEW-01 a 09 usaron Ollama 0.40.18 y QW-NEW-10 a 12, 0.40.19 con el mismo digest de modelo. También cambió el entorno Python/SQLite. La configuración y las duraciones archivadas no permiten atribución causal.
- Las pruebas caracterizan escenarios nominales, datos sintéticos y dobles. El núcleo de 31 archivos acredita el verificador de plantillas. Las pruebas aisladas de código se respaldan con sus propios registros.
- La identidad de EXP-001 a EXP-003, la fuente de los requisitos y el alcance de SonarQube requieren evidencia primaria. [Limitaciones del estudio](../06-analisis/limitaciones.md)

## 9. Documentación que debe solicitarse

| Material | Fuente que debe facilitarlo | Requisito que permite resolver |
|---|---|---|
| Word original del evaluador | Deivy, con el evaluador si corresponde | Cotejar la fuente de R01–R08 y OA-01. |
| Hilo original del Issue #27 y todos sus adjuntos | Deivy o custodio autorizado | Confirmar alcance, rutas, criterios y observación de SonarQube, especialmente R04 y OA-01. |
| Lista exacta de las tres correcciones académicas | Deivy, confirmada con el evaluador | Cotejar fallos y correcciones de R06. |
| Correspondencia de EXP-001, EXP-002 y EXP-003 | Deivy o autor de la asignación | Atribuir cada caso y revisión para R02 y R03. |
| Prompts históricos originales con sesión y fecha | Deivy o titular del registro | Completar R01 y reforzar R02. |
| Respuestas históricas íntegras y metadatos de modelo | Deivy o titular del registro | Cotejar R02, R05 y R06. |
| Comandos y resultados históricos, entorno y retornos | Deivy o ejecutor de los experimentos | Resolver R03 y cotejar la cobertura de R07. |
| Código analizado por SonarQube, revisión y alcance | Lukas | Verificar el corpus de OA-01. |
| Registros originales del escáner e identificación de la corrida | Lukas | Vincular los JSON recibidos con la rama, fecha, revisión y alcance analizado. Solicitar cobertura y Quality Gate si están disponibles. |
| Versiones, analizadores, perfil, reglas y exclusiones efectivos | Lukas | Acreditar los parámetros de la corrida exportada. |
| Autorizaciones de distribución y restricciones de acceso | Deivy, Lukas y los titulares de los materiales respectivos | Delimitar inclusión y anexos para R08. |
| Licencias pendientes y avisos aplicables | Titulares, con Deivy y Lukas como contactos | Acreditar derechos del proyecto, código, informes y terceros para R08. Si se pretendiera distribuir binarios, acreditar por separado los avisos de esas versiones. |

## 10. Propuesta actualizada de inventario

El listado de [361 rutas del plan anterior](plan-paquete-entrega.md) es una base histórica. Todas siguen presentes. La unión con las **77 rutas de archivos** de `evidencias-validacion-nucleo/` (incluidas **15** del complemento Java), [la validación del núcleo](validacion-nucleo-reproducible.md), [la auditoría de preempaquetado](auditoria-preempaquetado.md) y este informe añade **80 rutas distintas**, para **441 candidatas**. Es un inventario de custodia propuesto. La elegibilidad de cada copia de distribución se decidirá según la [auditoría de privacidad](auditoria-privacidad-distribucion.md) y las condiciones de la [auditoría de preempaquetado](auditoria-preempaquetado.md).

| Modalidad | Composición propuesta y tratamiento |
|---|---|
| A · Archivo maestro privado | Custodiar las 441 candidatas, con originales, evidencias restringidas y los 32 manifiestos. Preservar estructura, huellas y control de acceso. |
| B · Paquete académico | Proponer informe de cierre, matriz, documentación técnica, catálogo, CSV, guía, y artefactos autorizados para seguir las sesiones y verificar el núcleo. Incorporar registros nuevos de validación y del complemento según permisos y necesidad. Usar anexos restringidos para originales necesarios con datos de equipo o contenido sensible. Documentar cada exclusión, el efecto sobre enlaces y las comprobaciones parciales de manifiestos. |
| C · Paquete público | Selección de documentación y materiales de reproducción con permiso explícito y licencias acreditadas. Excluir originales restringidos, datos de equipo y evidencias sin derecho de difusión. Revisar los nuevos registros con el mismo criterio y documentar los derivados autorizados y sus huellas. |

Para B y C, aplicar la exclusión prevista de Pantallazo 14, base Git, credenciales, cachés, pesos, binarios y salidas temporales fuera de la lista aprobada. Los registros que contienen rutas locales, datos de terceros o contenido sensible requieren una decisión explícita sobre acceso y tratamiento. Las cifras anteriores de B y C son propuestas históricas y su recuento queda pendiente de la lista autorizada.

Los ocho archivos recibidos de Lukas se registran como ampliación posterior del inventario de custodia. La propuesta de entrega condiciona su inclusión y la de los derivados a revisión de privacidad, derechos y alcance. [Propuesta de inventario](plan-paquete-entrega.md#materiales-recibidos-de-lukas)

## 11. Criterios de aceptación

- **Cierre técnico acreditado.** Doce expedientes evaluados, 18 filas CSV, 342 comprobaciones de integridad, resultados independientes documentados, doce plantillas, nueve cotejos en aislamiento y dos fechas Java nominales verificadas.
- **Aceptación académica pendiente.** Contrastar la fuente primaria del Issue, resolver las atribuciones exigidas o registrar ausencias confirmadas y aplicar el criterio del evaluador.
- **Aceptación del paquete pendiente.** Aprobar modalidad, destinatarios, permisos, licencias y lista exacta. Conservar huellas y registrar exclusiones. Antes de entregar la futura copia autorizada, verificar sus rutas, navegación, manifiestos aplicables y comprobaciones permitidas en un entorno separado.

## 12. Dictamen técnico

**Las comprobaciones técnicas previstas quedan cerradas dentro del alcance de las evidencias archivadas.** La nota complementaria resuelve el pendiente de la segunda fecha que conserva el informe sellado anterior. Siguen abiertos los requisitos académicos consignados en la matriz y la aceptación del paquete. Este cierre conserva las evidencias existentes y se limita a la documentación.

## 13. Próximas acciones estrictamente necesarias

1. Solicitar a Deivy el Word o la exportación autorizada del Issue con adjuntos, la lista de las tres correcciones y la asignación EXP. Solicitar a Lukas los artefactos enumerados para OA-01.
2. Con esa evidencia, cotejar los requisitos y acordar con los titulares el alcance, los destinatarios, los permisos, las licencias y los anexos.
3. Tras la autorización, fijar la lista de entrega y verificar la copia académica conforme a los criterios anteriores.
