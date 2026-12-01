from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

with TemporaryDirectory(prefix="py-001-sqlite-") as directory:
    path = Path(directory) / "sintetica.db"
    assert not path.exists()
    connection = sqlite3.connect(path)
    try:
        assert path.is_file()
        print("connect: success; new SQLite file exists")
        try:
            connection.execute("SELECT id, nombre, rol FROM usuarios")
        except sqlite3.OperationalError as error:
            print(f"execute: {type(error).__name__}: {error}")
        else:
            raise AssertionError("expected missing table error")
    finally:
        connection.close()

assert not path.parent.exists()
print("connection closed and temporary directory removed")
