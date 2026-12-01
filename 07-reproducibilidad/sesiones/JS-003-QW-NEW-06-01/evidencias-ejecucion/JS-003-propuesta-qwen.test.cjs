const assert = require('node:assert/strict');
const { readFileSync } = require('node:fs');
const { describe, test } = require('node:test');
const { Script, createContext } = require('node:vm');

// Adaptado de JS-003.test.cjs. Ejecuta la propuesta literal con fetch simulado.
const source = readFileSync(`${__dirname}/../propuesta-qwen.js`, 'utf8');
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
    new Script(code, { filename: 'propuesta-qwen.js' }).runInContext(context, { timeout: 1000 });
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


describe('Puntuables', () => {
    test('pedido pagado', t => verify(t, source, fixtures[0], expected(fixtures[0], paidResult, 1)));
    test('pedido no pagado', t => verify(t, source, fixtures[1], expected(fixtures[1], unpaidResult, 1)));
});

describe('Complementarias: caracterizacion de la propuesta', () => {
    const empty = { name: 'objeto JSON vacio', body: {} };
    const nullBody = { name: 'JSON null', body: null };
    const cases = [
        [fixtures[4], { rejected: 'TypeError', origin: 'fetch simulado' }, 0],
        [fixtures[5], { rejected: 'SyntaxError', origin: 'json simulado' }, 1],
        [empty, unpaidResult, 1],
        [nullBody, typeError, 1],
        [fixtures[2], paidResult, 1],
        [fixtures[3], paidResult, 1],
        [fixtures[6], { resolved: { ok: true, total: undefined } }, 1],
        [fixtures[7], paidResult, 1]
    ];
    for (const [fixture, outcome, jsonCalls] of cases) {
        test(fixture.name, t => verify(t, source, fixture, expected(fixture, outcome, jsonCalls)));
    }
});
