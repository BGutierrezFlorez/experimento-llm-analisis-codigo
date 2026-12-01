# JS-001 — Evidencia de Ollama y pruebas con Node.js

## Evidencia parcial de la sesión con el modelo

- **Prompt utilizado.** Texto literal pendiente de recuperar. El [informe previo](JS-001.md) conserva la síntesis del análisis.
- **Respuesta parcial.** La [captura 8](<../02-entorno/evidencias/Pantallazo 8.png>) conserva el diagnóstico sobre comillas y validación. La [captura 9](<../02-entorno/evidencias/Pantallazo 9.png>) muestra el razonamiento sobre la edad 20 y la afirmación de seguridad. La [captura 10](<../02-entorno/evidencias/Pantallazo 10.png>) contiene el bloque propuesto, que coincide visualmente con el [archivo `_modificado.js`](<../03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_modificado.js>).
- **Identificación pendiente.** El informe previo consigna `qwen3.5:4b-q4_K_M` y atribuye la sesión a Ollama. Las capturas actuales carecen de una cabecera que confirme esa atribución. Quedan pendientes el prompt literal, la respuesta íntegra, la identificación y la configuración de la sesión.

## Diferencias con la versión final

El bloque visible en la captura 10 comprueba tipos y usa `isNaN` para la edad. La sonda documentada más abajo muestra que la variante local acepta `Infinity` y alterna retornos en los rechazos. La [versión final del evaluador](<../03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_final.js>) devuelve cadenas normalizadas, exige edad numérica entera y finita desde 18 años, y comprueba el formato básico del correo. Todas sus ramas de validación lanzan `TypeError`. El registro válido conserva la impresión y devolución del objeto. Las observaciones sobre `validateInput` y `seguro` se conservan como notas del juego anterior de imágenes, pendiente de recuperar. [Registro de hallazgos](JS-001-fallos-qwen.md)

## Pruebas ejecutadas con Node.js

Comandos ejecutados en PowerShell desde la raíz. Cada línea que imprime `exit=` registra el código de salida de la invocación anterior.

```powershell
$f = '03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_final.js'
node --version
"exit=$LASTEXITCODE"
node --check $f
"exit=$LASTEXITCODE"
node $f
"exit=$LASTEXITCODE"
node --test --test-reporter=spec '07-reproducibilidad/JS-001-final.test.cjs'
"exit=$LASTEXITCODE"
```

Salida observada:

```text
v26.13.1
exit=0
exit=0
Usuario registrado: { nombre: 'Carlos', edad: 20, correo: 'carlos@email.com' }
exit=0
Usuario registrado: { nombre: 'Carlos', edad: 20, correo: 'carlos@email.com' }
Usuario registrado: { nombre: 'Carlos', edad: 18, correo: 'carlos@email.com' }
✔ usuario válido de 20 años y espacios exteriores (4.0232ms)
✔ acepta el límite de 18 años (0.9032ms)
✔ nombre vacío (0.7002ms)
✔ nombre con espacios (0.1535ms)
✔ edad 17 (0.1532ms)
✔ edad Infinity (0.0844ms)
✔ edad NaN (0.1131ms)
✔ edad como texto (0.1032ms)
✔ edad decimal (0.1023ms)
✔ correo inválido (0.1823ms)
✔ nombre null (0.133ms)
✔ nombre undefined (0.08ms)
✔ edad null (0.1181ms)
✔ edad undefined (0.079ms)
✔ correo null (0.0541ms)
✔ correo undefined (0.0817ms)
ℹ tests 16
ℹ suites 0
ℹ pass 16
ℹ fail 0
ℹ cancelled 0
ℹ skipped 0
ℹ todo 0
ℹ duration_ms 146.5762
exit=0
```

La [captura 11](<../02-entorno/evidencias/Pantallazo 11.png>) corrobora las **16 pruebas aprobadas y 0 fallidas** de la versión del evaluador. El [ejecutor de pruebas](../07-reproducibilidad/JS-001-final.test.cjs) verifica el objeto y la normalización de espacios en el caso válido, la aceptación del límite de 18 años y el tipo de excepción de cada entrada inválida. Se probaron datos `null` y `undefined` por separado en cada campo.

### Comprobación de la variante local

La sonda carga el archivo sin editarlo en un contexto de Node.js y silencia sus mensajes de consola para registrar los valores devueltos.

```powershell
@'
const fs = require('node:fs');
const vm = require('node:vm');
const archivo = process.argv[2];
const contexto = vm.createContext({ console: { log() {} } });
vm.runInContext(fs.readFileSync(archivo, 'utf8'), contexto, { filename: archivo });
const { registrarUsuario } = contexto;
console.log('Infinity aceptado:', registrarUsuario('Carlos', Infinity, 'carlos@email.com').edad === Infinity);
console.log('Nombre vacío retorna null:', registrarUsuario('', 20, 'carlos@email.com') === null);
console.log('Edad 17 retorna undefined:', registrarUsuario('Carlos', 17, 'carlos@email.com') === undefined);
'@ | node - '03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_modificado.js'
"exit=$LASTEXITCODE"
```

```text
Infinity aceptado: true
Nombre vacío retorna null: true
Edad 17 retorna undefined: true
exit=0
```

## Limitaciones

El registro de ejecución corresponde a Node.js. Las capturas 8–10 aportan evidencia visual parcial. La sonda se ejecutó sobre el archivo local y las 16 pruebas sobre la versión final del evaluador. Quedan pendientes el prompt literal, la sesión completa, la procedencia exacta de la variante local y la confirmación de cuáles son las tres correcciones solicitadas por el revisor.
