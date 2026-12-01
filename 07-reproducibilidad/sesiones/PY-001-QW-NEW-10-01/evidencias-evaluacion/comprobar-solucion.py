import ast
import contextlib
import io
import json
from pathlib import Path
import sqlite3
from unittest.mock import patch

path = Path(__file__).with_name("solucion-qwen.py")
tree = ast.parse(path.read_bytes(), filename=str(path))
imports, function, example = tree.body
assert isinstance(imports, ast.Import) and [a.name for a in imports.names] == ["sqlite3"]
assert isinstance(function, ast.FunctionDef) and function.name == "obtener_usuario"
assert isinstance(example, ast.If)
namespace = {"__name__": "solucion_qwen_evaluada"}
exec(compile(ast.Module(body=[imports, function], type_ignores=[]), str(path), "exec"), namespace)
lookup = namespace["obtener_usuario"]
real_connect = sqlite3.connect
rows = [(1, "Carlos", "usuario"), (2, "Ana", "administrador"), (3, "O'Connor", "usuario")]
results = {}
for name, expected in [("Carlos", rows[0]), ("Ana", rows[1]), ("Inexistente", None),
                       ("O'Connor", rows[2]), ("carlos", None)]:
    db = real_connect(":memory:")
    try:
        db.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL UNIQUE, rol TEXT NOT NULL)")
        db.executemany("INSERT INTO usuarios VALUES (?, ?, ?)", rows)
        with patch.object(sqlite3, "connect", return_value=db) as connect:
            actual = lookup(name)
        connect.assert_called_once_with("usuarios.db")
        assert actual == expected, (name, actual)
        try:
            db.cursor()
        except sqlite3.ProgrammingError:
            closed = True
        else:
            closed = False
        assert closed
        results[name] = {"resultado": actual, "conexion_cerrada": closed}
    finally:
        db.close()

def observe(fail_at=None, error_type=sqlite3.OperationalError):
    calls = []

    def record(name, *arguments):
        calls.append([name, *arguments])
        if name == fail_at:
            raise error_type("fallo sintetico de " + name)

    class ConnectionDouble:
        def cursor(self):
            record("cursor")
            return self

        def execute(self, sql, params):
            assert sql == "SELECT id, nombre, rol FROM usuarios WHERE nombre = ?"
            assert type(params) is tuple and params == ("O'Connor",)
            record("execute", sql, params)

        def fetchone(self):
            record("fetchone")
            return rows[2]

        def close(self):
            record("close")

    def connect(path):
        record("connect", path)
        return ConnectionDouble()

    output = io.StringIO()
    with patch.object(sqlite3, "connect", side_effect=connect), contextlib.redirect_stdout(output):
        value = lookup("O'Connor")
    return {"resultado": value, "llamadas": calls, "stdout": output.getvalue(), "excepcion_propagada": False}

success = observe()
assert success["resultado"] == rows[2]
assert [call[0] for call in success["llamadas"]] == ["connect", "cursor", "execute", "fetchone", "close"]
errors = {}
for step, kind in [("execute", sqlite3.OperationalError), ("fetchone", sqlite3.OperationalError), ("execute", RuntimeError)]:
    observation = observe(step, kind)
    assert observation["resultado"] is None and observation["stdout"]
    expected = ["connect", "cursor", "execute"]
    if step == "fetchone":
        expected.append("fetchone")
    assert [call[0] for call in observation["llamadas"]] == expected
    errors[f"{step}/{kind.__name__}"] = observation
print(json.dumps({"sqlite_sintetico": results, "doble_exito": success, "dobles_errores": errors}, indent=2))
