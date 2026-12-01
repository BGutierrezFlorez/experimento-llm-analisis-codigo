"""Independent SQLite probes. No code from the model or original is executed."""
import contextlib
import json
import os
from pathlib import Path
import sqlite3
import tempfile

query = "SELECT id, nombre, rol FROM usuarios WHERE nombre = ?"
out = {}
with contextlib.closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nombre TEXT, rol TEXT)")
    db.executemany("INSERT INTO usuarios VALUES (?, ?, ?)",
                   [(1, "Carlos", "usuario"), (2, "O'Connor", "usuario"), (3, "Carlos", "editor")])
    for name, expected in [("Carlos", (1, "Carlos", "usuario")),
                           ("O'Connor", (2, "O'Connor", "usuario")), ("Inexistente", None)]:
        cursor = db.execute(query + " ORDER BY id", (name,))
        try:
            result = cursor.fetchone()
            assert result == expected
            out[name] = {"primera_fila": result}
            if name == "Carlos":
                assert cursor.fetchone() == (3, "Carlos", "editor")
                out[name]["segunda_fila_disponible"] = True
        finally:
            cursor.close()

with tempfile.TemporaryDirectory(prefix="qw12-rutas-") as temp:
    cwd = Path.cwd()
    paths = {}
    try:
        for folder in ("primero", "segundo"):
            location = Path(temp) / folder
            location.mkdir()
            os.chdir(location)
            relative = Path("usuarios.db")
            assert not relative.exists()
            with contextlib.closing(sqlite3.connect("usuarios.db")) as db:
                actual = Path(db.execute("PRAGMA database_list").fetchone()[2]).resolve()
                assert actual == relative.resolve() and relative.is_file()
                paths[folder] = {"creada": True, "ruta_relativa_al_temporal": str(actual.relative_to(Path(temp).resolve()))}
    finally:
        os.chdir(cwd)
    assert paths["primero"] != paths["segundo"]
    out["rutas_relativas"] = paths

db = sqlite3.connect(":memory:")
calls = []
try:
    with contextlib.closing(db):
        calls.append("execute")
        db.execute(query, ("Carlos",))
        calls.append("close_del_flujo_normal")
except sqlite3.OperationalError as exc:
    assert calls == ["execute"]
    out["error_sqlite"] = {"tipo": type(exc).__name__, "mensaje": str(exc),
                           "propagado": True, "cierre_en_flujo_normal_alcanzado": False}
else:
    raise AssertionError("Expected missing-table error")
finally:
    db.close()
try:
    db.execute("SELECT 1")
except sqlite3.ProgrammingError:
    out["error_sqlite"]["cierre_del_arnes_verificado"] = True
else:
    raise AssertionError("Connection remains open")
print(json.dumps(out, indent=2))
