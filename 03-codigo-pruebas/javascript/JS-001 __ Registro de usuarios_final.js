function registrarUsuario(nombre, edad, correo) {
    const nombreNormalizado = typeof nombre === 'string' ? nombre.trim() : '';
    if (!nombreNormalizado) {
        throw new TypeError('El nombre es obligatorio');
    }

    if (!Number.isInteger(edad) || edad < 18) {
        throw new TypeError('La edad debe ser un número entero, finito y mayor o igual a 18');
    }

    const correoNormalizado = typeof correo === 'string' ? correo.trim() : '';
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(correoNormalizado)) {
        throw new TypeError('El formato de correo electrónico es inválido');
    }

    const usuario = { nombre: nombreNormalizado, edad, correo: correoNormalizado };
    console.log('Usuario registrado:', usuario);
    return usuario;
}

module.exports = { registrarUsuario };

if (require.main === module) {
    registrarUsuario('Carlos', 20, 'carlos@email.com');
}
