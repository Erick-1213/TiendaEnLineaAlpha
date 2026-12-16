"""Reglas de personalización y precios de las pizzas."""

from copy import deepcopy

# Los precios se guardan en centavos para evitar errores de redondeo.
_OPCIONES = {
    "tamanos": [
        {"id": "personal", "nombre": "Personal", "centavos": 800},
        {"id": "mediana", "nombre": "Mediana", "centavos": 1200},
        {"id": "familiar", "nombre": "Familiar", "centavos": 1800},
    ],
    "masas": [
        {"id": "tradicional", "nombre": "Tradicional", "centavos": 0},
        {"id": "delgada", "nombre": "Delgada", "centavos": 0},
    ],
    "extras": [
        {"id": "pepperoni", "nombre": "Pepperoni", "centavos": 200},
        {"id": "champiñones", "nombre": "Champiñones", "centavos": 150},
        {"id": "queso", "nombre": "Queso extra", "centavos": 175},
        {"id": "aceitunas", "nombre": "Aceitunas", "centavos": 125},
    ],
}


def obtener_opciones():
    return deepcopy(_OPCIONES)


def _precio(grupo, identificador, etiqueta):
    for opcion in _OPCIONES[grupo]:
        if opcion["id"] == identificador:
            return opcion["centavos"]
    raise ValueError(f"Selecciona un {etiqueta} válido.")


def calcular_total(seleccion):
    if not isinstance(seleccion, dict):
        raise ValueError("La selección debe ser válida.")
    total = _precio("tamanos", seleccion.get("tamano"), "tamaño")
    masa = seleccion.get("masa")
    if masa:
        total += _precio("masas", masa, "tipo de masa")
    extras = seleccion.get("extras", [])
    if not isinstance(extras, list) or any(not isinstance(e, str) for e in extras):
        raise ValueError("Los ingredientes adicionales deben ser una lista válida.")
    if len(extras) != len(set(extras)):
        raise ValueError("No se permiten ingredientes duplicados.")
    for extra in extras:
        total += _precio("extras", extra, "ingrediente")
    return total / 100


def agregar_al_carrito(seleccion):
    if not isinstance(seleccion, dict):
        raise ValueError("La selección debe ser válida.")
    _precio("tamanos", seleccion.get("tamano"), "tamaño")
    _precio("masas", seleccion.get("masa"), "tipo de masa")
    total = calcular_total(seleccion)
    return {
        "tamano": seleccion["tamano"],
        "masa": seleccion["masa"],
        "extras": list(seleccion.get("extras", [])),
        "total": total,
    }
