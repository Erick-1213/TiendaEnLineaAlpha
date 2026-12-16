import tempfile
import unittest
from pathlib import Path

from app import crear_app


class PruebasAplicacion(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)

        self.app = crear_app({
            "TESTING": True,
            "SECRET_KEY": "clave-de-pruebas",
            "DATABASE": str(
                Path(temporal.name) / "tienda.sqlite3"
            ),
            "PEDIDOS_DATABASE": str(
                Path(temporal.name) / "pedidos.sqlite3"
            ),
            "ADMIN_TOKEN": "clave-de-pruebas",
        })
        self.cliente = self.app.test_client()

    def test_pagina_de_personalizacion(self):
        respuesta = self.cliente.get("/")
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("Arma tu pizza", respuesta.get_data(as_text=True))

    def test_cotizacion_cambia_con_extras(self):
        seleccion = {
            "tamano": "mediana",
            "masa": "delgada",
            "extras": [],
        }
        respuesta = self.cliente.post("/api/total", json=seleccion)
        self.assertEqual(respuesta.json["total"], 12)

        seleccion["extras"].append("pepperoni")
        respuesta = self.cliente.post("/api/total", json=seleccion)
        self.assertEqual(respuesta.json["total"], 14)

    def test_carrito_rechaza_seleccion_incompleta(self):
        for seleccion in (
            {},
            {"tamano": "personal"},
            {"masa": "tradicional"},
        ):
            with self.subTest(seleccion=seleccion):
                respuesta = self.cliente.post(
                    "/api/carrito",
                    json=seleccion,
                )
                self.assertEqual(respuesta.status_code, 400)

        respuesta = self.cliente.get("/api/carrito")
        self.assertEqual(respuesta.json["pizzas"], [])

    def test_carrito_guarda_y_separa_sesiones(self):
        seleccion = {
            "tamano": "personal",
            "masa": "tradicional",
            "extras": ["queso"],
        }
        respuesta = self.cliente.post(
            "/api/carrito",
            json=seleccion,
        )
        self.assertEqual(respuesta.status_code, 201)
        self.assertEqual(respuesta.json["pizza"]["total"], 9.75)

        respuesta = self.cliente.get("/api/carrito")
        self.assertEqual(len(respuesta.json["pizzas"]), 1)

        otro_cliente = self.app.test_client()
        respuesta = otro_cliente.get("/api/carrito")
        self.assertEqual(respuesta.json["pizzas"], [])

    def test_rechaza_extras_desconocidos_o_duplicados(self):
        for extras in (["desconocido"], ["queso", "queso"]):
            respuesta = self.cliente.post(
                "/api/carrito",
                json={
                    "tamano": "familiar",
                    "masa": "delgada",
                    "extras": extras,
                },
            )
            self.assertEqual(respuesta.status_code, 400)


if __name__ == "__main__":
    unittest.main()
