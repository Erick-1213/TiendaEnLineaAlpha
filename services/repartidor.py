from datetime import datetime
from urllib.parse import quote_plus
from decimal import Decimal


def tomar_pedido(pedido):
    if pedido["estado"] != "Listo para entrega":
        return False

    pedido["estado"] = "En camino"
    return True


def obtener_datos_entrega(pedido):
    return {
        "direccion": pedido["direccion"],
        "telefono": pedido["telefono"],
        "metodo_pago": pedido["metodo_pago"]
    }


def generar_enlace_mapa(direccion):
    direccion_codificada = quote_plus(direccion)

    return (
        "https://www.google.com/maps/search/"
        f"?api=1&query={direccion_codificada}"
    )


def obtener_cobro(pedido):
    if pedido["metodo_pago"] == "En línea":
        return {"monto": 0, "cambio": 0}

    total = Decimal(str(pedido["total"]))
    paga_con = pedido.get("paga_con")

    cambio = None

    if paga_con is not None:
        cambio = Decimal(str(paga_con)) - total

    return {"monto": total, "cambio": cambio}


def entregar_pedido(pedido):
    if pedido["estado"] != "En camino":
        return False

    pedido["estado"] = "Entregado"
    pedido["hora_entrega"] = datetime.now()

    return True