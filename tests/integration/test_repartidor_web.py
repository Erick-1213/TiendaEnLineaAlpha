import unittest
from app import app


class TestRepartidorWeb(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True

        app.config["REPARTIDOR_PEDIDOS"] = [
            {
                "id": 1,
                "estado": "Listo para entrega",
                "cliente": "Cliente de prueba",
                "direccion": "Av. Amazonas, Quito",
                "telefono": "0991234567",
                "metodo_pago": "Contra entrega",
                "total": 15,
                "paga_con": 20
            },
            {
                "id": 2,
                "estado": "En preparación"
            }
        ]

        self.cliente = app.test_client()

    def test_listar_pedidos_disponibles(self):
        respuesta = self.cliente.get(
            "/api/repartidor/pedidos"
        )

        self.assertEqual(respuesta.status_code, 200)

        datos = respuesta.get_json()

        self.assertEqual(len(datos["disponibles"]), 1)
        self.assertEqual(datos["disponibles"][0]["id"], 1)

    def test_tomar_pedido_disponible(self):
        respuesta = self.cliente.post(
            "/api/repartidor/pedidos/1/tomar"
        )

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(
            respuesta.get_json()["estado"],
            "En camino"
        )

    def test_rechazar_pedido_en_preparacion(self):
        respuesta = self.cliente.post(
            "/api/repartidor/pedidos/2/tomar"
        )

        self.assertEqual(respuesta.status_code, 409)

    def test_finalizar_entrega(self):
        self.cliente.post(
            "/api/repartidor/pedidos/1/tomar"
        )

        respuesta = self.cliente.post(
            "/api/repartidor/pedidos/1/entregar"
        )

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(
            respuesta.get_json()["estado"],
            "Entregado"
        )

        self.assertIsNotNone(
            respuesta.get_json()["hora_entrega"]
        )


if __name__ == "__main__":
    unittest.main()