# Conclusiones

**Alcance histórico:** el texto siguiente describe los registros anteriores de JAVA-001 y JS-001, no las cuatro sesiones nuevas ni las conclusiones finales del Issue #27.

En JAVA-001, Qwen propuso formatear un objeto `LocalDate`, pero afirmó incorrectamente que el original no compilaba. El original compiló con advertencia y produjo una salida incorrecta. La propuesta del modelo introdujo una diferencia entre dos identificadores que sí impidió compilar. La corrección independiente del evaluador compiló y ejecutó con éxito para la fecha fija `20-11-2026`. [Informe y transcripción de JAVA-001](../05-resultados/JAVA-001.md)

En JS-001, la respuesta visible discrepa del original sobre las comillas. La sonda mostró que la variante local admite `Infinity` y usa retornos mixtos. La identidad de la sesión sigue pendiente. Las 16 pruebas aprobadas verifican la implementación independiente del evaluador para las entradas cubiertas. [Hallazgos](../05-resultados/JS-001-fallos-qwen.md) · [Resultados de Node.js](../05-resultados/JS-001-prueba-ollama.md)

Estos casos permiten comprobar diagnósticos y propuestas concretas. La evidencia disponible deja pendientes la atribución completa de JS-001, la sesión anterior de JAVA-001 y la identificación de JAVA-002. El análisis de Lukas con SonarQube usó código distinto y fue independiente, por lo que los resultados todavía no constituyen una comparación directa. [Limitaciones](limitaciones.md)

## Doce sesiones experimentales de Qwen 3.5 4B

Qwen fue útil para formular hipótesis sobre fragmentos y producir correcciones que pasaron casos nominales, como los dos puntos de espera en JS-003 y la búsqueda parametrizada en PY-001. También identificó controles que ameritan revisión defensiva. La evaluación mostró diagnósticos de compilación erróneos, ramas inalcanzables tratadas como ejecutadas, supresión de errores y una interpretación incorrecta del contexto de SQLite.

La supervisión humana permitió distinguir intención de comportamiento, y las pruebas automatizadas permitieron comprobar compilación, retornos, excepciones y ciclo de vida de recursos. La validez sintáctica permite analizar o ejecutar una propuesta; la validez funcional requiere observar su contrato; la seguridad exige además evaluar alcanzabilidad, origen de entradas, permisos y contexto. Una propuesta útil puede requerir revisión antes de integrarse.

Estas conclusiones describen las doce combinaciones seleccionadas y sus evidencias locales. Las implementaciones y pruebas independientes pertenecen al evaluador. [Resultados comparativos](resultados-comparativos.md) · [Limitaciones metodológicas](limitaciones.md)

Las exportaciones de Lukas documentan alertas por regla y medidas de calidad de `fastapi-crudrouter`. Su alcance permite estudiar la complementariedad metodológica con Qwen. Las conclusiones experimentales de estas doce sesiones corresponden a los cuatro casos de Deivy. [Resultados de SonarQube](resultados-sonarqube-lukas.md) · [Comparación metodológica](relacion-llm-sonarqube.md)
