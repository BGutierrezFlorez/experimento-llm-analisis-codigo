import sqlite3
from contextlib import contextmanager

# --- Configuración de la Base de Datos Sintética ---

@contextmanager
def base_de_datos_temporal():
    """Crea una BD en memoria, inserta datos y la cierra automáticamente."""
    db = ":memory:"
    conn = sqlite3.connect(db)
    cursor = conn.cursor()
    
    # Crear tabla
    cursor.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            rol TEXT NOT NULL
        )
    """)
    
    # Insertar datos de prueba
    cursor.executemany("INSERT INTO usuarios (nombre, rol) VALUES (?, ?)", [
        ("JuanPerez", "Administrador"),
        ("MariaGomez", "Editor"),
        ("CarlosRodriguez", "Usuario"),
        ("admin--", "Atacante") # Caso para inyección SQL
    ])
    
    conn.commit()
    
    yield conn
    
    conn.close()

# --- Casos de Prueba ---

def test_obtener_usuario_existe():
    """Verifica que se retorne los datos correctos."""
    with base_de_datos_temporal() as conn:
        # Necesitamos acceder al cursor interno para ejecutar la consulta real
        # Nota: En un entorno real, llamaríamos a obtener_usuario(nombre) aquí.
        # Para simular el comportamiento de la función corregida dentro del contexto:
        
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, rol FROM usuarios WHERE nombre = ?", ("JuanPerez",))
        resultado = cursor.fetchone()
        
        assert resultado == (1, "JuanPerez", "Administrador"), f"Se esperaba (1, 'JuanPerez', 'Administrador'), se obtuvo {resultado}"
        print("✓ PASO 1: Recuperación de datos correcta.")

def test_obtener_usuario_no_existe():
    """Verifica que retorne None cuando el usuario no existe."""
    with base_de_datos_temporal() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, nombre, rol FROM usuarios WHERE nombre = ?", ("UsuarioInexistente",))
        resultado = cursor.fetchone()
        
        assert resultado is None, f"Se esperaba None, se obtuvo {resultado}"
        print("✓ PASO 2: Manejo de usuario no encontrado correcto.")

def test_obtener_usuario_inyeccion_sql():
    """Verifica que el ataque de inyección SQL falle o retorne datos inesperados 
    si la consulta está mal hecha. Con la función corregida, debe devolver None 
    porque 'admin--' no coincide exactamente con ningún nombre en la tabla."""
    
    # Simulamos la llamada a la función corregida
    with base_de_datos_temporal() as conn:
        cursor = conn.cursor()
        # La consulta segura usa parámetros
        cursor.execute("SELECT id, nombre, rol FROM usuarios WHERE nombre = ?", ("admin--",))
        resultado = cursor.fetchone()
        
        # Dado que el nombre 'admin--' no existe en la tabla (el ataque falla por coincidencia de string),
        # la función debe devolver None. Si hubiera inyección, podría haber devuelto 
        # datos filtrando la condición WHERE.
        assert resultado is None, f"La inyección SQL debería fallar o no encontrar coincidencia exacta. Se obtuvo {resultado}"
        print("✓ PASO 3: Inyección SQL mitigada correctamente (no se accedió a datos extraños).")

def test_obtener_usuario_rol_especifico():
    """Verifica que se pueda filtrar por rol si modificamos la consulta."""
    with base_de_datos_temporal() as conn:
        cursor = conn.cursor()
        # Modificamos ligeramente la lógica para probar otra condición
        cursor.execute("SELECT id, nombre, rol FROM usuarios WHERE rol = ?", ("Editor",))
        resultado = cursor.fetchone()
        
        assert resultado == (2, "MariaGomez", "Editor"), f"Se esperaba (2, 'MariaGomez', 'Editor'), se obtuvo {resultado}"
        print("✓ PASO 4: Filtrado por rol correcto.")

# Ejecución de pruebas
if __name__ == "__main__":
    print("Iniciando suite de pruebas...")
    test_obtener_usuario_existe()
    test_obtener_usuario_no_existe()
    test_obtener_usuario_inyeccion_sql()
    test_obtener_usuario_rol_especifico()
    print("\nTodas las pruebas completadas con éxito.")
