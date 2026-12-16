from flask import Blueprint, current_app, jsonify, render_template
from services.repartidor import (
    tomar_pedido,
    obtener_datos_entrega,
    generar_enlace_mapa,
    obtener_cobro,
    entregar_pedido,
)


repartidor_bp = Blueprint("repartidor", __name__)


def pedidos_demo():
    return [
        {
            "id": 1,
            "estado": "Listo para entrega",
            "cliente": "Cliente de ejemplo 1",
            "direccion": "Av. Amazonas, Quito",
            "telefono": "09XX XXX XXX",
            "metodo_pago": "Contra entrega",
            "total": 15,
            "paga_con": 20,
        },
        {
            "id": 2,
            "estado": "Listo para entrega",
            "cliente": "Cliente de ejemplo 2",
            "direccion": "Av. 6 de Diciembre, Quito",
            "telefono": "09XX XXX XXX",
            "metodo_pago": "En línea",
            "total": 12,
            "paga_con": None,
        },
        {
            "id": 3,
            "estado": "En camino",
            "cliente": "Cliente de ejemplo 3",
            "direccion": "Av. Colón, Quito",
            "telefono": "09XX XXX XXX",
            "metodo_pago": "Contra entrega",
            "total": 18,
            "paga_con": 20,
        },
        {"id": 4, "estado": "En preparación"},
    ]


def obtener_pedidos():
    return current_app.config.setdefault("REPARTIDOR_PEDIDOS", pedidos_demo())


def buscar_pedido(identificador):
    return next(
        (pedido for pedido in obtener_pedidos() if pedido["id"] == identificador),
        None,
    )


def datos_pedido(pedido):
    datos = {
        "id": pedido["id"],
        "estado": pedido["estado"],
        "cliente": pedido["cliente"],
        **obtener_datos_entrega(pedido),
        **obtener_cobro(pedido),
        "mapa": generar_enlace_mapa(pedido["direccion"]),
        "paga_con": pedido.get("paga_con"),
    }
    hora = pedido.get("hora_entrega")
    datos["hora_entrega"] = hora.isoformat(timespec="seconds") if hora else None
    return datos


def resumen_pedidos():
    resumen = {"disponibles": [], "en_camino": [], "entregados": []}
    grupos = {
        "Listo para entrega": "disponibles",
        "En camino": "en_camino",
        "Entregado": "entregados",
    }
    for pedido in obtener_pedidos():
        grupo = grupos.get(pedido["estado"])
        if grupo is not None:
            resumen[grupo].append(datos_pedido(pedido))
    return resumen


@repartidor_bp.get("/repartidor")
def panel_repartidor():
    return render_template("repartidor.html", **resumen_pedidos())


@repartidor_bp.get("/api/repartidor/pedidos")
def listar_pedidos():
    return jsonify(resumen_pedidos())


@repartidor_bp.post("/api/repartidor/pedidos/<int:identificador>/tomar")
def asignar_pedido(identificador):
    pedido = buscar_pedido(identificador)
    if pedido is None:
        return jsonify(error="Pedido no encontrado"), 404
    if not tomar_pedido(pedido):
        return jsonify(error="El pedido no está listo para entrega."), 409
    return jsonify(datos_pedido(pedido))


@repartidor_bp.post("/api/repartidor/pedidos/<int:identificador>/entregar")
def finalizar_pedido(identificador):
    pedido = buscar_pedido(identificador)
    if pedido is None:
        return jsonify(error="Pedido no encontrado"), 404
    if not entregar_pedido(pedido):
        return jsonify(error="El pedido no está en camino."), 409
    return jsonify(datos_pedido(pedido))
