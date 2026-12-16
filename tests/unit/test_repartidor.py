import unittest
from datetime import datetime
from services.repartidor import (
    tomar_pedido,
    obtener_datos_entrega,
    generar_enlace_mapa,
    obtener_cobro,
    entregar_pedido,
)


class TestRepartidor(unittest.TestCase):

    def setUp(self):
        self.pedido = {
            "id": 1,
            "estado": "Listo para entrega",
            "cliente": "Maria Perez",
            "direccion": "Av. Amazonas, Quito",
            "telefono": "0991234567",
            "metodo_pago": "Contra entrega",
            "total": 15,
            "paga_con": 20,
        }

    def test_tomar_pedido_listo(self):
        self.assertIs(tomar_pedido(self.pedido), True)

    def test_rechazar_pedido_en_preparacion(self):
        self.pedido["estado"] = "En preparación"
        self.assertIs(tomar_pedido(self.pedido), False)

    def test_obtener_datos_entrega(self):
        esperado = {
            "direccion": "Av. Amazonas, Quito",
            "telefono": "0991234567",
            "metodo_pago": "Contra entrega",
        }
        self.assertEqual(obtener_datos_entrega(self.pedido), esperado)

    def test_generar_enlace_mapa(self):
        esperado = (
            "https://www.google.com/maps/search/"
            "?api=1&query=Av.+Amazonas%2C+Quito"
        )
        self.assertEqual(generar_enlace_mapa(self.pedido["direccion"]), esperado)

    def test_pago_contra_entrega(self):
        self.assertEqual(obtener_cobro(self.pedido), {"monto": 15, "cambio": 5})

    def test_pedido_pagado_en_linea(self):
        self.pedido["metodo_pago"] = "En línea"
        self.assertEqual(obtener_cobro(self.pedido), {"monto": 0, "cambio": 0})

    def test_pago_sin_cambio_especificado(self):
        self.pedido["paga_con"] = None
        self.assertEqual(obtener_cobro(self.pedido), {"monto": 15, "cambio": None})

    def test_marcar_pedido_entregado(self):
        self.pedido["estado"] = "En camino"
        entregar_pedido(self.pedido)
        self.assertEqual(self.pedido["estado"], "Entregado")

    def test_registrar_hora_entrega(self):
        self.pedido["estado"] = "En camino"
        entregar_pedido(self.pedido)
        self.assertIsInstance(self.pedido.get("hora_entrega"), datetime)


if __name__ == "__main__":
    unittest.main()
