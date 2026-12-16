import os
import sys
import tempfile
import unittest


RAIZ_PROYECTO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RAIZ_PROYECTO not in sys.path:
    sys.path.insert(0, RAIZ_PROYECTO)

import database
from app import app
import app as app_module


class AppTest(unittest.TestCase):

    def setUp(self):
        self.directorio_temporal = tempfile.TemporaryDirectory()
        database.DATABASE = os.path.join(
            self.directorio_temporal.name,
            "pedidos_test.db"
        )
        database.inicializar_bd()

        app.config.update(TESTING=True)
        app.config.update(PROPAGATE_EXCEPTIONS=True)
        app.config.update(ADMIN_TOKEN="cambiar-esta-clave")
        app.config.update(
            DATABASE=os.path.join(
                self.directorio_temporal.name,
                "tienda_test.sqlite3"
            )
        )
        app.config.update(
            PEDIDOS_DATABASE=database.DATABASE
        )
        self.app = app.test_client()
        self.token = "cambiar-esta-clave"
        app_module.ADMIN_TOKEN = self.token

    def tearDown(self):
        self.directorio_temporal.cleanup()

    def test_pagina_de_seguimiento_responde_ok(self):
        respuesta = self.app.get("/seguimiento")

        self.assertEqual(respuesta.status_code, 200)
        self.assertIn(b"Seguimiento de tu pedido", respuesta.data)

    def test_pagina_personalizacion_es_la_inicio(self):
        respuesta = self.app.get("/")

        self.assertEqual(respuesta.status_code, 200)
        self.assertIn(b"Arma tu pizza", respuesta.data)

    def test_pagina_administrativa_responde_ok(self):
        respuesta = self.app.get("/admin")

        self.assertEqual(respuesta.status_code, 200)
        self.assertIn(b"Actualizar pedido", respuesta.data)

    def test_consulta_pedido_existente(self):
        respuesta = self.app.get("/api/pedidos/1001")

        self.assertEqual(respuesta.status_code, 200)
        datos = respuesta.get_json()
        self.assertEqual(datos["id"], 1001)
        self.assertEqual(datos["cliente"], "Cliente de prueba")
        self.assertEqual(datos["estado"], "En preparación")

    def test_consulta_pedido_inexistente(self):
        respuesta = self.app.get("/api/pedidos/9999")

        self.assertEqual(respuesta.status_code, 404)
        self.assertEqual(
            respuesta.get_json()["error"],
            "Pedido no encontrado"
        )

    def test_actualiza_estado_con_autorizacion(self):
        respuesta = self.app.put(
            "/api/pedidos/1001/estado",
            headers={"X-Admin-Token": self.token},
            json={"estado": "En horno"}
        )

        self.assertEqual(respuesta.status_code, 200)
        datos = respuesta.get_json()
        self.assertEqual(datos["pedido"]["estado"], "En horno")
        self.assertIn("actualizado correctamente", datos["mensaje"])

    def test_no_actualiza_sin_autorizacion(self):
        respuesta = self.app.put(
            "/api/pedidos/1001/estado",
            json={"estado": "Entregado"}
        )

        self.assertEqual(respuesta.status_code, 401)
        self.assertIn("No autorizado", respuesta.get_json()["error"])

    def test_rechaza_estado_invalido(self):
        respuesta = self.app.put(
            "/api/pedidos/1001/estado",
            headers={"X-Admin-Token": self.token},
            json={"estado": "Cancelado"}
        )

        self.assertEqual(respuesta.status_code, 400)
        datos = respuesta.get_json()
        self.assertEqual(datos["error"], "Estado no válido")
        self.assertEqual(datos["estados_permitidos"], database.ESTADOS)

    def test_actualizacion_pedido_inexistente(self):
        respuesta = self.app.put(
            "/api/pedidos/9999/estado",
            headers={"X-Admin-Token": self.token},
            json={"estado": "En camino"}
        )

        self.assertEqual(respuesta.status_code, 404)
        self.assertEqual(
            respuesta.get_json()["error"],
            "El pedido no existe"
        )

    def test_los_cuatro_estados_estan_definidos(self):
        self.assertEqual(
            database.ESTADOS,
            [
                "En preparación",
                "En horno",
                "En camino",
                "Entregado"
            ]
        )


if __name__ == "__main__":
    unittest.main()