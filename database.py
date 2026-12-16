"""Almacenamiento local del carrito en SQLite."""

import json
import sqlite3
from contextlib import closing
from pathlib import Path


def _conectar(ruta):
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    conexion = sqlite3.connect(ruta)
    conexion.row_factory = sqlite3.Row
    conexion.execute(
        "CREATE TABLE IF NOT EXISTS carrito "
        "(id INTEGER PRIMARY KEY, sesion TEXT NOT NULL, pizza TEXT NOT NULL)"
    )
    conexion.commit()
    return conexion


def guardar_pizza(ruta, sesion, pizza):
    with closing(_conectar(ruta)) as conexion:
        with conexion:
            conexion.execute(
                "INSERT INTO carrito (sesion, pizza) VALUES (?, ?)",
                (sesion, json.dumps(pizza, ensure_ascii=False)),
            )


def listar_pizzas(ruta, sesion):
    with closing(_conectar(ruta)) as conexion:
        filas = conexion.execute(
            "SELECT pizza FROM carrito WHERE sesion = ? ORDER BY id", (sesion,)
        ).fetchall()
        return [json.loads(fila["pizza"]) for fila in filas]
