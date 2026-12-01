# Comprobaciones aisladas de VerifyTemplates

| Comprobación | Alcance | Código de salida | Resultado |
|---|---:|---:|---|
| Original, registro conservado | 22 archivos | 1 | El verificador se detuvo en el primer `prompt.txt` ausente, de `JS-001-QW-NEW-01-01`. [Comando registrado](comandos-plantillas-java.json) · [stdout](plantillas-nucleo-22.stdout.txt) · [stderr](plantillas-nucleo-22.stderr.txt) |
| Nueva comprobación aislada | 22 archivos base y 9 prompts | 0 | Doce plantillas verificadas: nueve prompts archivados idénticos y tres comprobaciones de original y plantilla. [Huellas de las nueve copias](huellas-revalidacion-plantillas-31.json) |

La comprobación original no se repitió. La copia nueva se preparó desde el repositorio según las rutas y huellas del [inventario existente](inventario.json). Se comprobaron las 31 rutas y sus bytes, y las nueve huellas adicionales coincidieron también con los manifiestos de sesión. El [registro previo de otra copia de 31](plantillas-copia-31.stdout.txt) se conserva como evidencia independiente.

En la raíz de la copia temporal `plantillas-31-revalidacion-9b08ac70aecd423cb66684cc5e0122b8` se ejecutó:

```powershell
pwsh -NoProfile -NonInteractive -File './07-reproducibilidad/Invoke-JS001Comprension.ENM-001.ps1' -VerifyTemplates
```

El verificador reconstruye el prompt a partir del catálogo y el código original, y exige cotejarlo byte a byte con el `prompt.txt` archivado para `QW-NEW-01` a `QW-NEW-09`. Para `QW-NEW-10` a `QW-NEW-12` verifica el original y la plantilla sin exigir una copia archivada del prompt.

**Decisión para la entrega:** conservar 22 archivos como alcance de la comprobación original y definir 31 como el mínimo para la verificación completa de plantillas con el ejecutor sellado y el catálogo actuales. La ampliación consiste exclusivamente en los nueve `prompt.txt` del registro de huellas.
