import json
import sqlite3
import tempfile
from pathlib import Path

results = {}
with tempfile.TemporaryDirectory(prefix="sqlite-contexto-") as temp:
    path = Path(temp) / "prueba.sqlite"
    for exceptional in (False, True):
        db = sqlite3.connect(path, autocommit=sqlite3.LEGACY_TRANSACTION_CONTROL)
        try:
            db.execute("CREATE TABLE IF NOT EXISTS datos (valor TEXT)")
            label = "revertida" if exceptional else "confirmada"
            error = RuntimeError("salida sintetica")
            caught = None
            try:
                with db as active:
                    assert active is db
                    active.execute("INSERT INTO datos VALUES (?)", (label,))
                    assert active.in_transaction
                    if exceptional:
                        raise error
            except RuntimeError as exc:
                caught = exc
            assert (caught is error) if exceptional else (caught is None)
            assert not db.in_transaction
            assert db.execute("SELECT 1").fetchone() == (1,)
            observer = sqlite3.connect(path)
            try:
                rows = observer.execute("SELECT valor FROM datos ORDER BY rowid").fetchall()
                assert rows == [("confirmada",)]
            finally:
                observer.close()
            results[label] = {"transaccion_finalizada": True, "visible_desde_otra_conexion": rows,
                              "sigue_abierta": True, "excepcion_propagada": caught is error}
        finally:
            db.close()
        try:
            db.execute("SELECT 1")
        except sqlite3.ProgrammingError:
            results[label]["cierre_explicito_del_arnes_verificado"] = True
        else:
            raise AssertionError("La conexion deberia estar cerrada")
print(json.dumps(results, indent=2))
