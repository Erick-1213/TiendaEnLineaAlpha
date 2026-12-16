
import os
import secrets
from functools import wraps

from flask import Flask, render_template, jsonify, request, current_app
from flask import session

import database
from database import (
    inicializar_bd,
    obtener_pedido,
    actualizar_estado,
    ESTADOS
)
from services.pizza import agregar_al_carrito, calcular_total, obtener_opciones

def requiere_autorizacion(funcion):
    @wraps(funcion)
    def decorada(*args, **kwargs):
        token = request.headers.get("X-Admin-Token")
        admin_token = current_app.config["ADMIN_TOKEN"]

        if not admin_token or token != admin_token:
            return jsonify({
                "error": "No autorizado para actualizar pedidos"
            }), 401

        return funcion(*args, **kwargs)

    return decorada


def crear_app(config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
        DATABASE=os.path.join(app.instance_path, "tienda.sqlite3"),
        PEDIDOS_DATABASE=os.environ.get("PEDIDOS_DATABASE", "pedidos.db"),
        ADMIN_TOKEN=os.environ.get("ADMIN_TOKEN", "cambiar-esta-clave"),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    if config:
        app.config.update(config)

    database.DATABASE = app.config["PEDIDOS_DATABASE"]

    @app.route("/")
    def inicio():
        return render_template(
            "personalizacion.html",
            opciones=obtener_opciones()
        )

    @app.route("/seguimiento")
    def seguimiento():
        return render_template("seguimiento.html")

    @app.route("/admin")
    def administrador():
        return render_template("admin.html")

    @app.post("/api/total")
    def total():
        try:
            return jsonify(
                total=calcular_total(request.get_json(silent=True))
            )
        except ValueError as error:
            return jsonify(error=str(error)), 400

    @app.route("/api/carrito", methods=["GET", "POST"])
    def carrito():
        if "carrito_id" not in session:
            session["carrito_id"] = secrets.token_urlsafe(24)

        if request.method == "GET":
            pizzas = database.listar_pizzas(
                app.config["DATABASE"],
                session["carrito_id"]
            )
            return jsonify(pizzas=pizzas)

        try:
            pizza = agregar_al_carrito(request.get_json(silent=True))
        except ValueError as error:
            return jsonify(error=str(error)), 400

        database.guardar_pizza(
            app.config["DATABASE"],
            session["carrito_id"],
            pizza
        )
        return jsonify(pizza=pizza), 201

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

    return app


app = crear_app()
ADMIN_TOKEN = app.config["ADMIN_TOKEN"]


if __name__ == "__main__":
    inicializar_bd()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
