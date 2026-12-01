"""Referencia nueva del evaluador para el contrato sintético de PY-001."""

import sqlite3


def obtener_usuario(nombre_usuario):
    conexion = sqlite3.connect("usuarios.db")
    try:
        cursor = conexion.cursor()
        cursor.execute(
            "SELECT id, nombre, rol FROM usuarios WHERE nombre = ?",
            (nombre_usuario,),
        )
        return cursor.fetchone()
    finally:
        conexion.close()
