function registrarUsuario(nombre, edad, correo) {
    // Validación de entrada: Tipos básicos requeridos
    if (typeof nombre !== 'string' || !nombre.trim() ||
        typeof edad !== 'number' || isNaN(edad) ||
        typeof correo !== 'string') {

        console.log('Por favor, verifica que todos los datos sean válidos.');
        return null;
    }

    // Validación de Nombre: No vacío ni solo espacios
    if (nombre.trim() === "") {
        console.log('El nombre es obligatorio');
        return;
    }

    // Validación de Edad: Mayor de 18 y número válido
    if (edad < 18 || edad <= 0) {
        console.log('El usuario debe ser mayor de edad');
        return;
    }

    // Validación básica del correo (opcional pero recomendada con regex)
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(correo)) {
        console.log('El formato de correo electrónico es inválido');
        return;
    }

    const usuario = {
        nombre: nombre.trim(), // Normalizar espacios
        edad: edad,
        correo: correo
    };

    console.log('Usuario registrado:', usuario);
    return usuario;
}

// Ejemplo de uso correcto
const resultado = registrarUsuario("Carlos", 20, "carlos@email.com");

if (resultado) {
    console.log('Registro exitoso.');
} else {
    console.log('Error durante el registro.');
}
