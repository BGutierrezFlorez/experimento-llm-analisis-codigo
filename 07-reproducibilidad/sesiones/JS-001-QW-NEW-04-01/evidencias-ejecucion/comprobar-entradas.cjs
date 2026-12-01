const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { inspect } = require('node:util');
const { createContext, Script } = require('node:vm');

const program = new Script(readFileSync(process.argv[2], 'utf8'), { filename: process.argv[2] });
const invoke = new Script('registrarUsuario(...inputs)');
const baseline = ['Persona Sintética', 20, 'persona@example.test'];
const groups = [
    ['nombre', ['Nombre sintético', '', null, undefined, '   ', 42], [1]],
    ['edad', [20, 18, 17, '20', 'abc', NaN, undefined, Infinity, null, 18.5], [2, 8]],
    ['correo', ['registro@example.test', '', 'sin-arroba', null, undefined, 42], []]
];
const labels = ['nombre', 'edad', 'correo'];
const rejected = ['El nombre es obligatorio', 'El usuario debe ser mayor de edad'];
const type = value => value === null ? 'null (typeof: object)' : typeof value;
let failures = 0;
function check(group, inputs, rejection) {
    const logs = [];
    const context = createContext({ inputs, console: { log: (...args) => logs.push(structuredClone(args)) } });
    const returned = rejection === undefined ? Object.fromEntries(labels.map((k, i) => [k, inputs[i]])) : undefined;
    const expected = { logs: returned ? [['Usuario registrado:', returned]] : [[rejected[rejection]]], returned, exception: null };
    let observed;
    let phase = 'carga';
    try {
        program.runInContext(context, { timeout: 1000 });
        logs.length = 0;
        phase = 'llamada';
        observed = { logs, returned: structuredClone(invoke.runInContext(context, { timeout: 1000 })), exception: null };
    } catch (error) {
        observed = { logs, exception: { phase, name: error.name, message: error.message } };
    }
    let pass = true;
    try { assert.deepStrictEqual(observed, expected); } catch { failures++; pass = false; }
    console.log(inspect({ group, inputs: inputs.map((value, i) => ({ field: labels[i], value, type: type(value) })), expected, observed, pass }, { depth: null, colors: false, compact: false }));
}
for (const [groupIndex, [group, values, rejectionIndices]] of groups.entries()) {
    values.forEach((value, index) => {
        const inputs = [...baseline];
        inputs[groupIndex] = value;
        check(group, inputs, rejectionIndices.includes(index) ? groupIndex : undefined);
    });
}
check('precedencia de guardas', ['', 17, baseline[2]], 0);
process.exitCode = failures ? 1 : 0;
