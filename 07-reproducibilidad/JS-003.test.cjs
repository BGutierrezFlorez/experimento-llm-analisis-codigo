const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { describe, test } = require('node:test');
const { Script, createContext } = require('node:vm');

const source = readFileSync(`${__dirname}/../03-codigo-pruebas/javascript/JS-003-codigo-pruebas.js`, 'utf8');
const url = 'https://api.tienda.local/pedidos/';
const paid = { estado: 'PAGADO', monto: 125 };
const validId = 'pedido-sintetico';
const fixtures = [
    { name: 'pedido pagado', body: paid },
    { name: 'pedido no pagado', body: { estado: 'NO_PAGADO' } },
    { name: 'HTTP 404', status: 404, body: paid },
    { name: 'HTTP 500', status: 500, body: paid },
    { name: 'fallo de red', network: true },
    { name: 'JSON inválido', invalidJson: true },
    { name: 'monto ausente', body: { estado: 'PAGADO' } },
    { name: 'null (inválido solo bajo el contrato de cadena no vacía)', id: null, body: paid }
];

function addAwait(code, call) {
    assert.equal(code.split(call).length, 2, `Se esperaba una sola llamada a ${call}`);
    return code.replace(call, () => `await ${call}`);
}

// Referencias y controles negativos del evaluador, no código generado por Qwen.
const fetchOnly = addAwait(source, 'fetch(');
const jsonOnly = addAwait(source, 'respuesta.json(');
const minimal = addAwait(fetchOnly, 'respuesta.json(');

async function observe(code, fixture) {
    const events = [];
    const id = Object.hasOwn(fixture, 'id') ? fixture.id : validId;
    const networkError = new TypeError('Fallo de red sintético');
    const parseError = new SyntaxError('JSON inválido sintético');
    const response = {
        status: fixture.status ?? 200,
        ok: fixture.status === undefined,
        async json() {
            events.push({ method: 'json' });
            if (fixture.invalidJson) throw parseError;
            return structuredClone(fixture.body);
        }
    };
    function fetchDouble(...args) {
        events.push({ method: 'fetch', args });
        const request = fixture.network ? Promise.reject(networkError) : Promise.resolve(response);
        // El original abandona esta promesa. Aislamos ese rechazo sin cambiar la promesa entregada al código.
        if (fixture.network) void request.catch(() => {});
        return request;
    }
    // Solo se carga la fuente local y sus variantes controladas; vm no es un sandbox para código no confiable.
    const context = createContext({ fetch: fetchDouble, id });
    new Script(code, { filename: 'JS-003-codigo-pruebas.js' }).runInContext(context, { timeout: 1000 });
    try {
        const value = await new Script('procesarPedido(id)').runInContext(context, { timeout: 1000 });
        return { events, outcome: { resolved: structuredClone(value) } };
    } catch (error) {
        return { events, outcome: { rejected: error.name, origin: error === networkError ? 'fetch simulado' : error === parseError ? 'json simulado' : 'código probado' } };
    }
}

function expected(fixture, outcome, jsonCalls = 0) {
    const suffix = Object.hasOwn(fixture, 'id') ? String(fixture.id) : validId;
    return { events: [{ method: 'fetch', args: [url + suffix] }, ...Array.from({ length: jsonCalls }, () => ({ method: 'json' }))], outcome };
}

async function verify(t, code, fixture, target) {
    const observed = await observe(code, fixture);
    // Una representación explícita mantiene visible la clave total con valor undefined.
    const encode = x => JSON.stringify(x, (_, value) => value === undefined ? { type: 'undefined' } : value);
    t.diagnostic(`esperado: ${encode(target)}`);
    t.diagnostic(`observado: ${encode(observed)}`);
    assert.deepStrictEqual(observed, target);
}

const typeError = { rejected: 'TypeError', origin: 'código probado' };
const paidResult = { resolved: { ok: true, total: 125 } };
const unpaidResult = { resolved: { ok: false, total: 0 } };

describe('A. Caracterización del original (reproducir el defecto no es corregirlo)', () => {
    for (const fixture of fixtures) {
        test(fixture.name, t => verify(t, source, fixture, expected(fixture, typeError)));
    }
});

describe('B. Corrección mínima independiente del evaluador', () => {
    test('pagado', t => verify(t, minimal, fixtures[0], expected(fixtures[0], paidResult, 1)));
    test('no pagado', t => verify(t, minimal, fixtures[1], expected(fixtures[1], unpaidResult, 1)));
    test('sin el primer await: la prueba nominal detecta el TypeError antes de json', async t => {
        await verify(t, jsonOnly, fixtures[0], expected(fixtures[0], typeError));
        await assert.rejects(verify(t, jsonOnly, fixtures[0], expected(fixtures[0], paidResult, 1)), { code: 'ERR_ASSERTION' });
    });
    test('sin el segundo await: la prueba nominal detecta la rama no pagada incorrecta', async t => {
        await verify(t, fetchOnly, fixtures[0], expected(fixtures[0], unpaidResult, 1));
        await assert.rejects(verify(t, fetchOnly, fixtures[0], expected(fixtures[0], paidResult, 1)), { code: 'ERR_ASSERTION' });
    });
});

describe('C. Robustez: límites observados de la corrección mínima, no criterios de negocio', () => {
    const targets = [
        [2, paidResult, 1], [3, paidResult, 1],
        [4, { rejected: 'TypeError', origin: 'fetch simulado' }, 0],
        [5, { rejected: 'SyntaxError', origin: 'json simulado' }, 1],
        [6, { resolved: { ok: true, total: undefined } }, 1],
        [7, paidResult, 1]
    ];
    for (const [i, outcome, jsonCalls] of targets) {
        const fixture = fixtures[i];
        test(fixture.name, t => verify(t, minimal, fixture, expected(fixture, outcome, jsonCalls)));
    }
    test.todo('Política no aprobada: distinguir forma de error HTTP, de red y de parseo del resultado de negocio');
    test.todo('Política no aprobada: definir requisitos de monto sin sustituirlo por un valor inventado');
    test.todo('Política no aprobada: si se exige cadena no vacía, rechazar null antes de fetch');
});
