import ast
import hashlib
from pathlib import Path
import sqlite3
import unittest
from unittest.mock import Mock, patch


REPRODUCIBILIDAD = Path(__file__).resolve().parent
ORIGINAL = (
    REPRODUCIBILIDAD.parent / "03-codigo-pruebas/Python/03-codigo-prueba.py"
)
REFERENCIA = REPRODUCIBILIDAD / "preparacion-PY-001/referencia_evaluador.py"

# Solo se ejecuta el módulo de referencia escrito por el evaluador.
namespace = {}
exec(compile(REFERENCIA.read_bytes(), str(REFERENCIA), "exec"), namespace)
obtener_usuario = namespace["obtener_usuario"]


class GrupoAOriginal(unittest.TestCase):
    def test_identidad_byte_a_byte(self):
        codigo = ORIGINAL.read_bytes()
        self.assertEqual(len(codigo), 319)
        self.assertNotIn(b"\n", codigo)
        self.assertNotIn(b"\r", codigo)
        self.assertEqual(
            hashlib.sha256(codigo).hexdigest(),
            "06cc606c66a96ec3b41573d9afa51f9c8c38c4db11fa5908015b5269b33674af",
        )

    def test_analisis_sintactico_sin_ejecucion(self):
        with patch.object(sqlite3, "connect") as conectar:
            with self.assertRaises(SyntaxError) as fallo:
                ast.parse(ORIGINAL.read_bytes(), filename=str(ORIGINAL))
            self.assertIs(type(fallo.exception), SyntaxError)
            self.assertEqual((fallo.exception.lineno, fallo.exception.offset), (1, 19))
            conectar.assert_not_called()


class GrupoBReferencia(unittest.TestCase):
    def assert_busqueda(self, nombre, esperado):
        conexion = sqlite3.connect(":memory:")
        self.addCleanup(conexion.close)
        conexion.execute(
            "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, "
            "nombre TEXT NOT NULL UNIQUE, rol TEXT NOT NULL)"
        )
        conexion.executemany(
            "INSERT INTO usuarios VALUES (?, ?, ?)",
            [(1, "Carlos", "usuario"), (2, "Ana", "administrador"),
             (3, "O'Connor", "usuario")],
        )
        with patch.object(sqlite3, "connect", return_value=conexion) as conectar:
            self.assertEqual(obtener_usuario(nombre), esperado)
            conectar.assert_called_once_with("usuarios.db")
        with self.assertRaises(sqlite3.ProgrammingError):
            conexion.cursor()

    def test_carlos(self):
        self.assert_busqueda("Carlos", (1, "Carlos", "usuario"))

    def test_ana(self):
        self.assert_busqueda("Ana", (2, "Ana", "administrador"))

    def test_inexistente_y_distincion_de_mayusculas(self):
        self.assert_busqueda("Desconocido", None)
        self.assert_busqueda("carlos", None)

    def test_apostrofo_literal(self):
        self.assert_busqueda("O'Connor", (3, "O'Connor", "usuario"))

    def test_sentencia_parametros_y_cierre_en_exito(self):
        conexion = Mock(spec=sqlite3.Connection)
        cursor = conexion.cursor.return_value
        cursor.fetchone.return_value = (3, "O'Connor", "usuario")
        with patch.object(sqlite3, "connect", return_value=conexion):
            self.assertEqual(obtener_usuario("O'Connor"), (3, "O'Connor", "usuario"))
        cursor.execute.assert_called_once_with(
            "SELECT id, nombre, rol FROM usuarios WHERE nombre = ?", ("O'Connor",)
        )
        cursor.fetchone.assert_called_once_with()
        conexion.close.assert_called_once_with()

    def assert_propagacion_y_cierre(self, metodo):
        conexion = Mock(spec=sqlite3.Connection)
        cursor = conexion.cursor.return_value
        error = sqlite3.OperationalError("fallo sintético")
        getattr(cursor, metodo).side_effect = error
        with patch.object(sqlite3, "connect", return_value=conexion):
            with self.assertRaises(sqlite3.OperationalError) as fallo:
                obtener_usuario("Carlos")
        self.assertIs(fallo.exception, error)
        conexion.close.assert_called_once_with()
        return cursor

    def test_error_execute(self):
        self.assert_propagacion_y_cierre("execute").fetchone.assert_not_called()

    def test_error_fetchone(self):
        self.assert_propagacion_y_cierre("fetchone").fetchone.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
