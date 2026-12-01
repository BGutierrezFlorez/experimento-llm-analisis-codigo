const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const { readFileSync } = require('node:fs');
const { join, resolve } = require('node:path');
const { Script, createContext } = require('node:vm');
const { inspect } = require('node:util');

const original = join(__dirname, 'codigo-original.js');
const cases = [['Carlos', 20], ['Carlos', 18], ['', 20], ['Carlos', 17], ['Carlos', '20']];

function observe(file) {
    const check = spawnSync(process.execPath, ['--check', file], { encoding: 'utf8', timeout: 5000 });
    if (check.error) throw check.error;
    assert.equal(check.status, 0, check.stderr || `Falló node --check: ${file}`);
    const program = new Script(readFileSync(file, 'utf8'), { filename: file });
    const call = new Script('registrarUsuario(...entradas)');
    function trace(inputs) {
        const logs = [];
        const context = createContext({
            console: { log: (...args) => logs.push(structuredClone(args)) },
            entradas: inputs && [...inputs, 'carlos@email.com']
        });
        function run(script) {
            try {
                return { returned: structuredClone(script.runInContext(context, { timeout: 1000 })), exception: null };
            } catch (error) {
                return { exception: { name: error.name, message: error.message } };
            }
        }
        const load = run(program);
        const exampleLogs = logs.splice(0);
        if (!inputs || load.exception) return { load, exampleLogs };
        const outcome = run(call);
        return { loadException: null, outcome, logs };
    }
    return { example: trace(), cases: cases.map(inputs => ({ inputs, ...trace(inputs) })) };
}

const baseline = observe(original);
if (process.argv[2]) {
    assert.deepStrictEqual(observe(resolve(process.argv[2])), baseline);
    console.log('Equivalencia observada en la llamada incluida y los cinco casos.');
} else {
    assert.equal(baseline.example.load.exception, null);
    assert.equal(baseline.example.exampleLogs.length, 1);
    for (const result of baseline.cases) assert.equal(result.outcome?.exception, null);
    console.log(inspect(baseline, { depth: null }));
}
