// Simulación de respuesta JSON
const mockRespuestaPendiente = {
  json: async () => ({ estado: "PENDIENTE", monto: 100.00 })
};

(async () => {
  const resultado = await mockRespuestaPendiente.json(); 
  // Lógica interna del código original:
  if (resultado.estado === "PAGADO") {
    console.log("Resultado esperado:", { ok: true, total: 100.00 });
  } else {
    console.log("Resultado esperado:", { ok: false, total: 0 });
  }
})();
