import sqlite3

def obtener_usuario(nombre_usuario):
    try:
        # 1. Conexión y Cursor dentro de un contexto 'with'
        with sqlite3.connect("usuarios.db") as conexion:
            cursor = conexion.cursor()
            
            # 2. Uso de parámetros para evitar inyección SQL
            consulta = "SELECT id, nombre, rol FROM usuarios WHERE nombre = ?"
            cursor.execute(consulta, (nombre_usuario,))
            
            resultado = cursor.fetchone()
            
            return resultado
    except sqlite3.Error as e:
        # 3. Manejo explícito de errores para observabilidad
        print(f"Error en la base de datos: {e}")
        return None
