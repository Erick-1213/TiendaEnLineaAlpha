
import os
from functools import wraps

from flask import Flask, render_template, jsonify, request

from database import (
    inicializar_bd,
    obtener_pedido,
    actualizar_estado,
    ESTADOS
)

app = Flask(__name__)

# Clave de demostración. Cambiar mediante variable de entorno
# antes de desplegar la aplicación.
ADMIN_TOKEN = os.environ.get(
    "ADMIN_TOKEN",
    "cambiar-esta-clave"
)


def requiere_autorizacion(funcion):
    @wraps(funcion)
    def decorada(*args, **kwargs):
        token = request.headers.get("X-Admin-Token")

        if not ADMIN_TOKEN or token != ADMIN_TOKEN:
            return jsonify({
                "error": "No autorizado para actualizar pedidos"
            }), 401

        return funcion(*args, **kwargs)

    return decorada


@app.route("/")
def inicio():
    return render_template("seguimiento.html")


@app.route("/admin")
def administrador():
    return render_template("admin.html")


@app.route("/api/pedidos/<int:pedido_id>", methods=["GET"])
def consultar_pedido(pedido_id):
    pedido = obtener_pedido(pedido_id)

    if pedido is None:
        return jsonify({
            "error": "Pedido no encontrado"
        }), 404

    return jsonify(pedido)


@app.route(
    "/api/pedidos/<int:pedido_id>/estado",
    methods=["PUT"]
)
@requiere_autorizacion
def cambiar_estado(pedido_id):
    datos = request.get_json(silent=True) or {}
    nuevo_estado = datos.get("estado")

    if nuevo_estado not in ESTADOS:
        return jsonify({
            "error": "Estado no válido",
            "estados_permitidos": ESTADOS
        }), 400

    actualizado = actualizar_estado(
        pedido_id,
        nuevo_estado
    )

    if not actualizado:
        return jsonify({
            "error": "El pedido no existe"
        }), 404

    return jsonify({
        "mensaje": "Estado actualizado correctamente",
        "pedido": obtener_pedido(pedido_id)
    })


if __name__ == "__main__":
    inicializar_bd()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
