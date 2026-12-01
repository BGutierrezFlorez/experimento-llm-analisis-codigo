const assert = require('node:assert/strict');
const test = require('node:test');
const { registrarUsuario } = require('../03-codigo-pruebas/javascript/JS-001 __ Registro de usuarios_final.js');

test('usuario válido de 20 años y espacios exteriores', () => {
    assert.deepEqual(registrarUsuario(' Carlos ', 20, ' carlos@email.com '), {
        nombre: 'Carlos',
        edad: 20,
        correo: 'carlos@email.com',
    });
});

test('acepta el límite de 18 años', () => {
    assert.equal(registrarUsuario('Carlos', 18, 'carlos@email.com').edad, 18);
});

const casosInvalidos = [
    ['nombre vacío', ['', 20, 'carlos@email.com'], /nombre/],
    ['nombre con espacios', ['   ', 20, 'carlos@email.com'], /nombre/],
    ['edad 17', ['Carlos', 17, 'carlos@email.com'], /edad/],
    ['edad Infinity', ['Carlos', Infinity, 'carlos@email.com'], /edad/],
    ['edad NaN', ['Carlos', NaN, 'carlos@email.com'], /edad/],
    ['edad como texto', ['Carlos', '20', 'carlos@email.com'], /edad/],
    ['edad decimal', ['Carlos', 20.5, 'carlos@email.com'], /edad/],
    ['correo inválido', ['Carlos', 20, 'carlos'], /correo/],
    ['nombre null', [null, 20, 'carlos@email.com'], /nombre/],
    ['nombre undefined', [undefined, 20, 'carlos@email.com'], /nombre/],
    ['edad null', ['Carlos', null, 'carlos@email.com'], /edad/],
    ['edad undefined', ['Carlos', undefined, 'carlos@email.com'], /edad/],
    ['correo null', ['Carlos', 20, null], /correo/],
    ['correo undefined', ['Carlos', 20, undefined], /correo/],
];

for (const [nombre, argumentos, mensaje] of casosInvalidos) {
    test(nombre, () => {
        assert.throws(() => registrarUsuario(...argumentos), {
            name: 'TypeError',
            message: mensaje,
        });
    });
}
