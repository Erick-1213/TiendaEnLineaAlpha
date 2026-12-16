import os
import secrets

from flask import Flask, jsonify, render_template, request, session

from database import guardar_pizza, listar_pizzas
from services.pizza import agregar_al_carrito, calcular_total, obtener_opciones


def crear_app(config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
        DATABASE=os.path.join(app.instance_path, "tienda.sqlite3"),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    if config:
        app.config.update(config)

    @app.get("/")
    def inicio():
        return render_template("personalizacion.html", opciones=obtener_opciones())

    @app.post("/api/total")
    def total():
        try:
            return jsonify(total=calcular_total(request.get_json(silent=True)))
        except ValueError as error:
            return jsonify(error=str(error)), 400

    @app.route("/api/carrito", methods=["GET", "POST"])
    def carrito():
        if "carrito_id" not in session:
            session["carrito_id"] = secrets.token_urlsafe(24)
        if request.method == "GET":
            return jsonify(pizzas=listar_pizzas(app.config["DATABASE"], session["carrito_id"]))
        try:
            pizza = agregar_al_carrito(request.get_json(silent=True))
        except ValueError as error:
            return jsonify(error=str(error)), 400
        guardar_pizza(app.config["DATABASE"], session["carrito_id"], pizza)
        return jsonify(pizza=pizza), 201

    return app


app = crear_app()

if __name__ == "__main__":
    app.run()
