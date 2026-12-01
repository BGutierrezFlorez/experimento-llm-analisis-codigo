import ast
import contextlib
import io
import json
from pathlib import Path
import sqlite3
from unittest.mock import patch

proposal = Path(__file__).with_name("propuesta-qwen.py")
tree = ast.parse(proposal.read_bytes(), filename=str(proposal))
assert [type(n) for n in tree.body] == [ast.Import, ast.FunctionDef]
namespace = {}
exec(compile(tree, str(proposal), "exec"), namespace)
lookup = namespace["obtener_usuario"]
connect = sqlite3.connect
rows = [(1, "Carlos", "usuario"), (2, "Ana", "administrador"), (3, "O'Connor", "usuario")]
results = {}
for name, expected in [("Carlos", rows[0]), ("Ana", rows[1]), ("Inexistente", None),
                       ("O'Connor", rows[2]), ("carlos", None)]:
    db = connect(":memory:")
    try:
        db.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nombre TEXT NOT NULL UNIQUE, rol TEXT NOT NULL)")
        db.executemany("INSERT INTO usuarios VALUES (?, ?, ?)", rows)
        db.commit()
        with patch.object(sqlite3, "connect", return_value=db) as mocked:
            value = lookup(name)
        mocked.assert_called_once_with("usuarios.db")
        assert value == expected
        assert db.execute("SELECT 1").fetchone() == (1,)
        results[name] = {"resultado": value, "conexion_sigue_abierta": True}
    finally:
        db.close()

def observe(fail_at=None):
    calls = []

    class Double:
        def __enter__(self):
            calls.append("enter")
            return self

        def __exit__(self, exc_type, exc, traceback):
            calls.append(["exit", exc_type.__name__ if exc_type else None])
            return False

        def cursor(self):
            calls.append("cursor")
            return self

        def execute(self, sql, params):
            assert sql == "SELECT id, nombre, rol FROM usuarios WHERE nombre = ?"
            assert type(params) is tuple and params == ("O'Connor",)
            calls.append(["execute", sql, params])
            if fail_at == "execute":
                raise sqlite3.OperationalError("fallo sintetico de execute")

        def fetchone(self):
            calls.append("fetchone")
            if fail_at == "fetchone":
                raise sqlite3.OperationalError("fallo sintetico de fetchone")
            return rows[2]

        def close(self):
            calls.append("close")

    def fake_connect(path):
        assert path == "usuarios.db"
        calls.append("connect")
        return Double()

    out = io.StringIO()
    with patch.object(sqlite3, "connect", side_effect=fake_connect), contextlib.redirect_stdout(out):
        value = lookup("O'Connor")
    labels = [c[0] if isinstance(c, list) else c for c in calls]
    expected = ["connect", "enter", "cursor", "execute"]
    if fail_at != "execute":
        expected.append("fetchone")
    assert labels == expected + ["exit"]
    assert calls[-1] == ["exit", "OperationalError" if fail_at else None]
    assert value == (None if fail_at else rows[2])
    assert ("fallo sintetico" in out.getvalue()) if fail_at else not out.getvalue()
    return {"llamadas": calls, "resultado": value, "stdout": out.getvalue(),
            "excepcion_propagada": False, "close_invocado": False}

print(json.dumps({"casos_sqlite": results, "doble_exito": observe(),
                  "error_execute": observe("execute"), "error_fetchone": observe("fetchone")}, indent=2))
