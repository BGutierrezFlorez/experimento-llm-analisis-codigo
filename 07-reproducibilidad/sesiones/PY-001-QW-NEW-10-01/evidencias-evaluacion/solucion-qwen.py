import sqlite3

def obtener_usuario(nombre_usuario):
    """
    Obtiene un usuario por su nombre utilizando parámetros de consulta 
    para prevenir inyección SQL y manejo de excepciones adecuado.
    
    Args:
        nombre_usuario (str): El nombre del usuario a buscar.
        
    Returns:
        tuple | None: Una tupla con (id, nombre, rol) si se encuentra, 
                      o None si no existe o ocurre un error crítico.
    """
    try:
        # Conectar a la base de datos (se asume que el archivo existe o se crea al primer uso)
        conexion = sqlite3.connect("usuarios.db")
        
        # Crear cursor y definir la consulta con parámetros
        # El segundo argumento es una tupla de valores para reemplazar los placeholders
        cursor = conexion.cursor()
        consulta = "SELECT id, nombre, rol FROM usuarios WHERE nombre = ?"
        
        cursor.execute(consulta, (nombre_usuario,))
        
        # Obtener el primer resultado
        resultado = cursor.fetchone()
        
        # Cerrar la conexión inmediatamente después de obtener los datos
        conexion.close()
        
        return resultado
        
    except sqlite3.Error as e:
        # Manejo específico para errores de base de datos
        print(f"Error al acceder a la base de datos: {e}")
        return None
    except Exception as e:
        # Manejo genérico para otros posibles errores
        print(f"Ocurrió un error inesperado: {e}")
        return None

# Ejemplo de uso (no se ejecuta automáticamente)
if __name__ == "__main__":
    usuario = obtener_usuario("JuanPerez")
    if usuario:
        print(f"Usuario encontrado: ID={usuario[0]}, Nombre={usuario[1]}, Rol={usuario[2]}")
    else:
        print("No se encontró el usuario o ocurrió un error.")
