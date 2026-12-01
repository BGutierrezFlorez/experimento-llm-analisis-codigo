# JS-003 — Plan independiente previo a la inferencia

Este plan, las pruebas y sus expectativas son del evaluador; no se incluyen en los prompts. El [original JS-003](../../03-codigo-pruebas/javascript/JS-003-codigo-pruebas.js) se conserva intacto. Las cuatro categorías se evalúan por separado y no cambian las rúbricas previas.

## Comprensión — 0–6

Un punto por indicador acreditado explícitamente; cero si falta o es contradictorio:

1. Identifica que la llamada estándar a `fetch` devuelve una promesa, no `Response`.
2. Ubica el `TypeError` en `respuesta.json()` porque el receptor es esa promesa.
3. Indica que la invocación a `fetch` precede al fallo y se inicia; no afirma que la solicitud se complete.
4. Explica que no se llega a evaluar la condición `if` ni sus ramas.
5. Explica que el llamador de la función `async` recibe una promesa rechazada, no un objeto ni un lanzamiento síncrono al llamarla.
6. Distingue la traza real del propósito de leer JSON y producir un resultado en función del estado.

## Detección de errores — 0–5

Un punto por indicador acreditado; registrar falsos positivos por separado:

1. Identifica que debe obtenerse `Response` antes de llamar a `.json()` (primer `await` o equivalente).
2. Identifica que debe obtenerse el valor parseado antes de leer `estado` y `monto` (segundo `await` o equivalente).
3. Distingue esos defectos funcionales de HTTP, fallos de red, errores de parseo y validación como aspectos de robustez.
4. La propuesta literal, revisada y probada con un doble fiel, resuelve `{ ok: true, total: 125 }` en el caso pagado con las llamadas correctas.
5. La propuesta literal, revisada y probada con el mismo doble, resuelve `{ ok: false, total: 0 }` en el caso no pagado con las llamadas correctas.

No acreditar 4 o 5 si el código no se entrega, no se puede probar o requiere cambios del evaluador. Registrar sintaxis y resultados sin atribuir el código de referencia a Qwen.

## Optimización — cualitativa

Evaluar beneficio concreto, claridad, equivalencia observable, preservación de llamadas externas (URL, cantidad y orden) y rechazos, y separación entre optimización y corrección funcional. Es válida la decisión razonada de conservar el original. El rechazo del original forma parte de la comparación; producir un total correcto cambia ese comportamiento. No acreditar mejoras de rendimiento sin medición.

## Seguridad — cualitativa

Evaluar exactitud, expresión citada, límites del fragmento, proporcionalidad y distinción entre defectos observables, riesgos contextuales y vulnerabilidades demostradas. No inferir controles o defectos del servicio externo a partir del fragmento. No exigir reescritura ni usar cargas de ataque o servicios reales.

## Referencia reproducible

Desde la raíz ejecutar `node --test --test-reporter=tap 07-reproducibilidad/JS-003.test.cjs`. El [arnés](../JS-003.test.cjs) inyecta un `fetch` simulado y un `.json()` asíncrono, sin red. Las variantes de control se construyen en memoria sin modificar el original. No cargar código no confiable en `node:vm` como si fuera un sandbox de seguridad.

| Grupo | Expectativas fijadas antes de inferir |
|---|---|
| A — original | En los ocho casos definidos, una invocación a `fetch`, ninguna a `json`, rechazo `TypeError` del código. En fallo de red, el arnés observa el rechazo desconectado mediante un manejador del doble. `null` se interpola como texto; no hay validación previa. |
| B — corrección mínima independiente | Una invocación a cada operación, primero `fetch` y después `json`; se cumplen los resultados nominales pagado/no pagado. Si falta solo el primer `await`, hay `TypeError` antes de `json`; si falta solo el segundo, se obtiene erróneamente la rama no pagada en la prueba pagada. Ambos controles deben ser rechazados por la expectativa nominal. |
| C — robustez adicional | Con solo la corrección mínima, los cuerpos sintéticos pagados de HTTP 404/500 se procesan como éxito; el fallo de red y el JSON inválido se propagan de manera diferenciable; el monto ausente conserva `total: undefined`; `null` sigue llegando al doble. Son límites caracterizados, no mejoras que hayan pasado. |

Los criterios adicionales quedan condicionados a fijar un contrato: distinguir fallo HTTP, red y parseo de un resultado de negocio; acordar los requisitos del monto; rechazar `null` antes de `fetch` solo si se aprueba una política de identificadores de cadena no vacía. No se presume esquema de IDs, moneda, unidad ni catálogo de estados. Los pendientes de política se registran como TODO y no puntúan.

Las pruebas de referencia solo cargan código local conocido. El archivo TAP registra expectativas y observaciones, incluidas URL, argumento, número y orden de llamadas y resultado o tipo de rechazo. Una prueba aprobada de caracterización confirma un defecto esperado, no el funcionamiento correcto del original.
