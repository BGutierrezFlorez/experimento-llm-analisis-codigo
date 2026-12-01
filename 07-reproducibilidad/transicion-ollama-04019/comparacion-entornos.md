# Transición de Ollama

Cliente y servidor de QW-NEW-09: 0.40.18. Cliente y servidor actuales: 0.40.19. La ruta actual del ejecutable se obtuvo de la resolución local del comando y consta en entorno-actual.json. El entorno sellado de QW-NEW-09 registró las versiones y el endpoint.

El modelo qwen3.5:4b conserva el digest, los 4 205 751 296 parámetros, la arquitectura qwen35 y la cuantización Q4_K_M. Coinciden la configuración, las capacidades completion, vision, tools y thinking, y los parámetros predeterminados temperature=1, top_k=20, top_p=0.95 y presence_penalty=1.5. La solicitud experimental conserva sus propios valores explícitos, incluido temperature=0.

Cambian las marcas modified_at y el orden de las mismas directivas PARAMETER en el Modelfile. Se verificaron por SHA-256 el manifiesto interno referenciado por el digest del API y los blobs de configuración, pesos, proyector, plantilla, licencia y parámetros que dicho manifiesto declara. El archivo local de la etiqueta es un contenedor que referencia ese manifiesto interno.

La política por plantilla se aplica en Prepare y Run con la revisión ENM-001. El diff registra también la extensión de VerifyTemplates que compara el noveno prompt archivado. Las doce plantillas se prueban sin invocar el motor.
