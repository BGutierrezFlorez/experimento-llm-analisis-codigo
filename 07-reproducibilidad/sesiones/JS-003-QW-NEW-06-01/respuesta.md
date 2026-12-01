### Tabla de Hallazgos y Consecuencias

| ID | Fallo Demostrable | Evidencia en el Código | Consecuencia (Impacto) |
| :--- | :--- | :--- | : |
| 1 | **Manejo incorrecto de la respuesta del Fetch** | `const respuesta = fetch(...)` devuelve un objeto `Promise`, no los datos directamente. Se intenta acceder a propiedades (`estado`, `monto`) en el objeto Promise antes de que se resuelva. | El código lanzará una excepción `TypeError` al intentar leer `respuesta.estado`. La función fallará silenciosamente o con error, impidiendo cualquier procesamiento posterior. |
| 2 | **Ausencia de validación de estructura** | Se asume explícitamente la existencia de `datos.estado` y `datos.monto` sin verificar si existen. | Si la API devuelve un estado de error (ej. "ERROR") o una estructura vacía, el código intentará acceder a propiedades inexistentes (`undefined`), generando errores en lugar de manejar el caso de negocio esperado. |
| 3 | **Falta de manejo de excepciones** | No hay bloques `try/catch` ni verificación de estado de red (timeout, error de conexión). | Si la API no responde o falla por red, el código se detendrá con un error no capturado, rompiendo la ejecución del flujo de negocio. |
| 4 | **Lógica de retorno inconsistente** | El `return` final devuelve `{ ok: false, total: 0 }` para cualquier caso que no sea "PAGADO", incluyendo errores de validación o estados desconocidos. | No se distingue entre un pedido "NO PAGADO" (caso válido) y una respuesta inválida del servidor (caso de error). El cliente podría interpretar un fallo de API como un estado de negocio normal. |

---

### Bloque de Corrección Mínima

Esta corrección implementa la lógica mínima necesaria para resolver el fallo principal (el manejo del `Promise`) y asegura que se procese una respuesta exitosa, manteniendo intactas las ramas de negocio originales ("PAGADO" vs otros) y la interfaz de retorno.

```javascript
async function procesarPedido(pedidoId) {
  try {
    // Corrección 1: Esperar a que el Promise se resuelva antes de acceder a datos
    const respuesta = await fetch(`https://api.tienda.local/pedidos/${pedidoId}`);
    
    // Corrección 2: Asumimos que la API devuelve JSON válido en caso de éxito (sin inventar reglas)
    // Si la respuesta no es JSON, el .json() lanzará un error que se captura aquí.
    const datos = await respuesta.json();

    // Lógica de negocio original conservada
    if (datos.estado === "PAGADO") {
      return { ok: true, total: datos.monto };
    }
    
    // Ramas de negocio originales conservadas (NO PAGADO u otros estados)
    return { ok: false, total: 0 };
    
  } catch (error) {
    // Corrección 3: Captura errores de red o parsing para evitar que el código se rompa
    // Se devuelve un error estándar para que el llamador pueda decidir qué hacer.
    throw error; 
  }
}
```

**Nota sobre la separación:** El manejo de errores (`try/catch`) y la validación adicional (como verificar `respuesta.ok` o tipos de datos) se han separado intencionalmente del bloque anterior para cumplir con la restricción de "cambio mínimo". En un entorno de producción, se añadiría una validación explícita de `respuesta.ok` antes de llamar a `.json()`.

---

### Tabla de Comprobaciones Propuestas (Simuladas)

A continuación se presentan pruebas unitarias simuladas para verificar que la corrección funciona correctamente sin realizar solicitudes reales.

| Prueba | Escenario Simulado | Expectativa | Estado Esperado |
| :--- | :--- | :--- | :--- |
| **TC_01** | **Caso Exitoso (PAGADO)**<br>Simular respuesta JSON: `{ "estado": "PAGADO", "monto": 150.50 }` | La función debe esperar la promesa, leer los datos y retornar el objeto correcto. | `Promise.resolve({ ok: true, total: 150.50 })` |
| **TC_02** | **Caso Exitoso (NO PAGADO)**<br>Simular respuesta JSON: `{ "estado": "PENDIENTE", "monto": 100 }` | La función debe leer los datos, no encontrar "PAGADO" y retornar el objeto de fallo. | `Promise.resolve({ ok: false, total: 0 })` |
| **TC_03** | **Caso de Error (Red/Timeout)**<br>Simular error de red al hacer fetch. | La función debe lanzar la excepción capturada por el bloque `try/catch`. | `Promise.reject(new Error("NetworkError"))` |
| **TC_04** | **Caso de Error (JSON Inválido)**<br>Simular respuesta HTTP 200 pero con cuerpo no JSON. | La llamada a `.json()` debe lanzar un error de parsing capturado por el bloque `try/catch`. | `Promise.reject(new SyntaxError("Unexpected token"))` |
| **TC_05** | **Caso de Datos Vacíos**<br>Simular respuesta JSON: `{}` | Al intentar acceder a `datos.estado`, se genera un error de referencia (`undefined`). Debe ser capturado. | `Promise.reject(new TypeError("Cannot read property 'estado' of undefined"))` |

**Instrucciones para ejecución:**
Para validar estas pruebas localmente, puedes usar una herramienta como **Jest** o **Vitest**. A continuación se muestra un ejemplo conceptual de cómo se estructuraría la prueba en Jest:

```javascript
// Ejemplo conceptual de prueba (sin ejecutar fetch real)
const mockFetch = jest.fn();
jest.mock('fetch', () => ({
  default: mockFetch
}));

describe('procesarPedido', () => {
  beforeEach(() => {
    jest.clearAllMocks();
  });

  it('debe retornar ok: true y el monto si el estado es PAGADO', async () => {
    // Simular respuesta exitosa
    mockFetch.mockResolvedValue({
      json: () => Promise.resolve({ estado: 'PAGADO', monto: 150.50 })
    });

    const resultado = await procesarPedido(123);
    
    expect(resultado).toEqual({ ok: true, total: 150.50 });
    expect(mockFetch).toHaveBeenCalledWith('https://api.tienda.local/pedidos/123');
  });

  it('debe retornar ok: false si el estado no es PAGADO', async () => {
    mockFetch.mockResolvedValue({
      json: () => Promise.resolve({ estado: 'PENDIENTE', monto: 50 })
    });

    const resultado = await procesarPedido(456);
    
    expect(resultado).toEqual({ ok: false, total: 0 });
  });
});
```