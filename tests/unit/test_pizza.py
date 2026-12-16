import unittest

from services.pizza import obtener_opciones, calcular_total, agregar_al_carrito


class PruebasPizza(unittest.TestCase):
    def test_opciones_disponibles(self):
        opciones = obtener_opciones()
        self.assertEqual(
            [item["nombre"] for item in opciones["tamanos"]],
            ["Personal", "Mediana", "Familiar"],
        )
        self.assertEqual(
            [item["nombre"] for item in opciones["masas"]],
            ["Tradicional", "Delgada"],
        )

    def test_total_al_agregar_y_quitar_extras(self):
        seleccion = {"tamano": "mediana", "masa": "tradicional", "extras": []}
        self.assertEqual(calcular_total(seleccion), 12)
        seleccion["extras"].append("pepperoni")
        self.assertEqual(calcular_total(seleccion), 14)
        seleccion["extras"].append("champiñones")
        self.assertEqual(calcular_total(seleccion), 15.5)
        seleccion["extras"].remove("pepperoni")
        self.assertEqual(calcular_total(seleccion), 13.5)
        seleccion["extras"].clear()
        self.assertEqual(calcular_total(seleccion), 12)

    def test_requiere_tamano_y_masa(self):
        with self.assertRaisesRegex(ValueError, "tamaño"):
            agregar_al_carrito({"masa": "tradicional", "extras": []})
        with self.assertRaisesRegex(ValueError, "masa"):
            agregar_al_carrito({"tamano": "personal", "extras": []})

    def test_agrega_pizza_valida(self):
        pizza = agregar_al_carrito(
            {"tamano": "mediana", "masa": "tradicional", "extras": ["pepperoni"]}
        )
        self.assertEqual(pizza["total"], 14)
        self.assertEqual(pizza["tamano"], "mediana")
        self.assertEqual(pizza["masa"], "tradicional")
        self.assertEqual(pizza["extras"], ["pepperoni"])


if __name__ == "__main__":
    unittest.main()
