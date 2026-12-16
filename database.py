
import sqlite3
from datetime import datetime, timedelta

DATABASE = "pedidos.db"

ESTADOS = [
    "En preparación",
    "En horno",
    "En camino",
    "Entregado"
]

TIEMPOS_ESTIMADOS = {
    "En preparación": 35,
    "En horno": 20,
    "En camino": 10,
    "Entregado": 0
}


def conectar():
    conexion = sqlite3.connect(DATABASE)
    conexion.row_factory = sqlite3.Row
    return conexion


def inicializar_bd():
    conexion = conectar()

    conexion.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente TEXT NOT NULL,
            estado TEXT NOT NULL,
            fecha_creacion TEXT NOT NULL,
            fecha_actualizacion TEXT NOT NULL,
            entrega_estimada TEXT NOT NULL
        )
    """)

    conexion.commit()

    # Pedido de demostración para poder probar el sistema.
    pedido = conexion.execute(
        "SELECT id FROM pedidos WHERE id = 1001"
    ).fetchone()

    if pedido is None:
        ahora = datetime.now()
        estimada = ahora + timedelta(minutes=35)

        conexion.execute("""
            INSERT INTO pedidos
            (id, cliente, estado, fecha_creacion,
             fecha_actualizacion, entrega_estimada)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            1001,
            "Cliente de prueba",
            "En preparación",
            ahora.isoformat(timespec="seconds"),
            ahora.isoformat(timespec="seconds"),
            estimada.isoformat(timespec="seconds")
        ))

    conexion.commit()
    conexion.close()


def obtener_pedido(pedido_id):
    conexion = conectar()

    pedido = conexion.execute(
        "SELECT * FROM pedidos WHERE id = ?",
        (pedido_id,)
    ).fetchone()

    conexion.close()

    return dict(pedido) if pedido else None


def actualizar_estado(pedido_id, nuevo_estado):
    if nuevo_estado not in ESTADOS:
        return False

    conexion = conectar()

    pedido = conexion.execute(
        "SELECT id FROM pedidos WHERE id = ?",
        (pedido_id,)
    ).fetchone()

    if pedido is None:
        conexion.close()
        return False

    ahora = datetime.now()
    minutos = TIEMPOS_ESTIMADOS[nuevo_estado]
    estimada = ahora + timedelta(minutes=minutos)

    conexion.execute("""
        UPDATE pedidos
        SET estado = ?,
            fecha_actualizacion = ?,
            entrega_estimada = ?
        WHERE id = ?
    """, (
        nuevo_estado,
        ahora.isoformat(timespec="seconds"),
        estimada.isoformat(timespec="seconds"),
        pedido_id
    ))

    conexion.commit()
    conexion.close()

    return True
