import tempfile
import unittest
from pathlib import Path

from app import crear_app


class PruebasAplicacion(unittest.TestCase):
    def setUp(self):
        self.temporal = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporal.cleanup)
        self.app = crear_app({
            "TESTING": True,
            "SECRET_KEY": "clave-de-pruebas",
            "DATABASE": str(Path(self.temporal.name) / "pruebas.sqlite3"),
        })
        self.cliente = self.app.test_client()

    def test_pagina_de_personalizacion(self):
        respuesta = self.cliente.get("/")
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("Arma tu pizza", respuesta.get_data(as_text=True))

    def test_cotizacion_cambia_con_extras(self):
        seleccion = {"tamano": "mediana", "masa": "delgada", "extras": []}
        self.assertEqual(self.cliente.post("/api/total", json=seleccion).json["total"], 12)
        seleccion["extras"].append("pepperoni")
        self.assertEqual(self.cliente.post("/api/total", json=seleccion).json["total"], 14)
        seleccion["extras"].clear()
        self.assertEqual(self.cliente.post("/api/total", json=seleccion).json["total"], 12)

    def test_carrito_rechaza_seleccion_incompleta(self):
        for seleccion in ({}, {"tamano": "personal"}, {"masa": "tradicional"}):
            with self.subTest(seleccion=seleccion):
                respuesta = self.cliente.post("/api/carrito", json=seleccion)
                self.assertEqual(respuesta.status_code, 400)
        self.assertEqual(self.cliente.get("/api/carrito").json["pizzas"], [])

    def test_carrito_guarda_y_separa_sesiones(self):
        seleccion = {"tamano": "personal", "masa": "tradicional", "extras": ["queso"]}
        respuesta = self.cliente.post("/api/carrito", json=seleccion)
        self.assertEqual(respuesta.status_code, 201)
        self.assertEqual(respuesta.json["pizza"]["total"], 9.75)
        self.assertEqual(len(self.cliente.get("/api/carrito").json["pizzas"]), 1)
        self.assertEqual(self.app.test_client().get("/api/carrito").json["pizzas"], [])

    def test_rechaza_extras_desconocidos_o_duplicados(self):
        for extras in (["desconocido"], ["queso", "queso"]):
            respuesta = self.cliente.post("/api/carrito", json={
                "tamano": "familiar", "masa": "delgada", "extras": extras
            })
            self.assertEqual(respuesta.status_code, 400)


if __name__ == "__main__":
    unittest.main()
