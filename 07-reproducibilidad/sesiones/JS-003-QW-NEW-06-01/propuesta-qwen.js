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
