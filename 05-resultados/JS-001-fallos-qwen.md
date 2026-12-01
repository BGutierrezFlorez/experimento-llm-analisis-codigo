# JS-001 — Hallazgos y evidencia de la respuesta atribuida a Qwen

El [original](<../03-codigo-pruebas/javascript/JS-001 — Registro de usuarios.js>) es la referencia para contrastar el diagnóstico. El código legible de la [captura 10](<../02-entorno/evidencias/Pantallazo 10.png>) coincide visualmente con la [variante local `_modificado.js`](<../03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_modificado.js>). Las imágenes son parciales. El prompt literal, la identidad del modelo, la sesión íntegra y la procedencia exacta de la variante siguen pendientes.

| ID | Hallazgo | Evidencia y estado | Corrección del evaluador o paso pendiente |
|---|---|---|---|
| QWEN-001 | La respuesta afirma que faltan comillas en `console.log` y describe una condición de nombre distinta del original. El archivo versionado contiene `nombre === ""` y los mensajes entre comillas. | Afirmación visible en la [captura 8](<../02-entorno/evidencias/Pantallazo 8.png>) y reiterada en la [captura 9](<../02-entorno/evidencias/Pantallazo 9.png>). La discrepancia con el original está confirmada. | Recuperar el prompt para distinguir un error de interpretación de una diferencia en el código enviado. |
| QWEN-002 | Las comprobaciones de tipo, `isNaN(edad)` y edad mínima dejan pasar `Infinity` numérico. | Condiciones visibles en la [captura 10](<../02-entorno/evidencias/Pantallazo 10.png>). La [sonda de Node.js](JS-001-prueba-ollama.md#comprobación-de-la-variante-local) confirmó la aceptación en `_modificado.js`. | Exigir `Number.isInteger(edad)` y edad mínima de 18. |
| QWEN-003 | El bloque alterna entre `return null` y `return` sin valor. | Retornos visibles en la [captura 10](<../02-entorno/evidencias/Pantallazo 10.png>). La sonda registró `null` para nombre vacío y `undefined` para edad 17. | Lanzar `TypeError` en las ramas de validación. |
| QWEN-004 | La validación inicial de nombre cubre la comprobación posterior de nombre vacío. La condición `edad < 18` ya cubre `edad <= 0`. | Confirmado por lectura estática de la [captura 10](<../02-entorno/evidencias/Pantallazo 10.png>) y de la variante local. | Normalizar una vez y validar cada campo sin comprobaciones redundantes. |
| QWEN-005 | La respuesta afirma que los cambios eliminan un posible riesgo de inyección. | Afirmación visible en la [captura 9](<../02-entorno/evidencias/Pantallazo 9.png>). La [captura 10](<../02-entorno/evidencias/Pantallazo 10.png>) muestra una comprobación básica del formato del correo. La protección alegada sigue sin prueba experimental. | Describir la validación de formato y la normalización con su alcance real. |

La [captura 9](<../02-entorno/evidencias/Pantallazo 9.png>) razona sobre una edad de 20 años. La [captura 11](<../02-entorno/evidencias/Pantallazo 11.png>) y el [registro de ejecución](JS-001-prueba-ollama.md) respaldan las **16 pruebas aprobadas de la versión final del evaluador**.

## Observaciones del juego anterior de capturas

Las notas anteriores describían otro bloque con `validateInput`, `throw new Error(...)` y `seguro`. Según esa revisión estática, el auxiliar aceptaba cadenas y habría rechazado el `20` numérico del ejemplo, mientras que la cadena `"Infinity"` habría llegado a `Number(edad)`. Las llamadas a `seguro(nombre)` y `seguro(correo)` habrían devuelto funciones. Queda pendiente recuperar esas imágenes para cotejar los hallazgos y vincularlos a su sesión.
