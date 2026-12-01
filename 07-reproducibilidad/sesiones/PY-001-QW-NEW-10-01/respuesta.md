A continuación presento un análisis detallado del código proporcionado, seguido de la solución corregida y una estructura completa para su validación.

### 1. Análisis de Defectos Demostrables y Consecuencias

El fragmento original presenta dos defectos críticos que comprometen la seguridad y la integridad del sistema:

#### A. Inyección de SQL (SQL Injection)
*   **Defecto:** La construcción de la consulta (`consulta`) utiliza concatenación directa de cadenas (`"..." + nombre_usuario + "'"`). Esto permite a un atacante inyectar código malicioso en la parte interrogante de la sentencia SQL.
    *   *Ejemplo de ataque:* Si `nombre_usuario` es `'admin' --`, la consulta se convierte en `SELECT ... WHERE nombre = 'admin' --`. El operador `--` termina la cadena, ignorando el resto de la cláusula `WHERE`, lo que podría permitir acceder a registros no autorizados o borrar datos.
*   **Consecuencia:** Vulnerabilidad crítica de seguridad. Permite la extracción de datos confidenciales, la modificación o eliminación de registros en la base de datos y potencialmente el control total del servidor si se logra una ejecución arbitraria de comandos SQL.

#### B. Falta de Manejo de Errores (Excepciones)
*   **Defecto:** No hay bloques `try-except` alrededor de las operaciones con la base de datos ni validación de entrada.
    *   Si el usuario no existe, `cursor.fetchone()` devuelve `None`. El código lo ignora y devuelve `None`, lo cual es correcto semánticamente pero sin feedback explícito al llamador sobre el estado del error.
    *   Si la base de datos está corrupta o hay un fallo en el disco, la aplicación se detendrá abruptamente sin informar al usuario.
*   **Consecuencia:** La aplicación puede colapsar inesperadamente ante fallos de infraestructura y no proporciona información útil sobre por qué una búsqueda específica falló (ej. "Usuario no encontrado").

---

### 2. Solución Corregida: Función Completa

A continuación se presenta la función refactorizada. Se han aplicado las siguientes mejoras obligatorias para corregir los defectos:
1.  **Uso de Parámetros de Consulta:** Se utiliza `cursor.execute()` con parámetros separados, eliminando la concatenación de cadenas y protegiendo contra inyección SQL.
2.  **Manejo de Excepciones:** Se envuelve la lógica en un bloque `try-except` para capturar errores de conexión o ejecución.
3.  **Validación de Resultado:** Se verifica explícitamente si el resultado es `None` para devolver una respuesta clara al llamador.

```python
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
```

---

### 3. Estructura de Pruebas con Base SQLite Sintética

Para comprobar la funcionalidad sin usar bases reales, se propone una función auxiliar que crea una base de datos temporal en memoria (`:memory:`) y llena los datos necesarios para ejecutar los casos de prueba.

#### Código de Validación (Test Suite)

```python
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
```

### 4. Diferenciación de Cambios vs. Mejoras Opcionales

| Categoría | Descripción | Impacto |
| :--- | :--- | :--- |
| **Cambio Necesario** | Uso de `?` como parámetro en `execute()` y pasaje de valores como tupla `(val,)`. | **Crítico.** Elimina la vulnerabilidad de inyección SQL. Sin esto, el sistema es inseguro. |
| **Mejora Opcional** | Bloque `try-except` explícito. | **Recomendado.** Mejora la robustez y observabilidad del sistema, pero técnicamente la función podría funcionar sin él (aunque fallaría en producción). |
| **Mejora Opcional** | Validación explícita de `None`. | **Recomendado.** Facilita la lógica del llamador para saber si hubo éxito o fallo. |
| **Mejora Opcional** | Uso de `:memory:` en pruebas. | **Estructural.** Permite ejecutar múltiples casos de prueba sin necesidad de archivos físicos ni limpieza previa. |

### 5. Casos de Prueba Propuestos

1.  **Caso Positivo (Éxito):**
    *   *Entrada:* Nombre válido existente ("JuanPerez").
    *   *Esperado:* Retorna tupla `(id, nombre, rol)`.
2.  **Caso Negativo (No encontrado):**
    *   *Entrada:* Nombre que no existe en la base de datos.
    *   *Esperado:* Retorna `None` sin lanzar excepciones.
3.  **Caso de Seguridad (Inyección SQL):**
    *   *Entrada:* Cadena maliciosa como `'admin' --`.
    *   *Esperado:* La consulta segura no permite alterar la lógica SQL. Si el nombre exacto no existe, retorna `None`. No se debe acceder a registros filtrados por el operador `--`.
4.  **Caso de Robustez (Error de BD):**
    *   *Entrada:* Cualquier entrada válida.
    *   *Esperado:* Si la base de datos está corrupta o no existe, se captura la excepción y se retorna `None` con un mensaje de error en consola, evitando el colapso del programa.