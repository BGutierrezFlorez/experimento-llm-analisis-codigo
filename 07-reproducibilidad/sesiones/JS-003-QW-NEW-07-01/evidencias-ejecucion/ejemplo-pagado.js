// Simulación de respuesta JSON
const mockRespuestaPagada = {
  json: async () => ({ estado: "PAGADO", monto: 50.50 })
};

(async () => {
  const resultado = await mockRespuestaPagada.json(); 
  // Lógica interna del código original:
  if (resultado.estado === "PAGADO") {
    console.log("Resultado esperado:", { ok: true, total: 50.50 });
  } else {
    console.log("Resultado esperado:", { ok: false, total: 0 });
  }
})();
