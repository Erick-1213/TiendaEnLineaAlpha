# Artesanal — Personalización de pizza (HU-01)

Aplicación Flask para elegir tamaño, masa e ingredientes adicionales, consultar el precio en tiempo real y añadir la pizza al carrito.

## Estructura

```text
TiendaEnLineaAlpha/
├── app.py
├── database.py
├── requirements.txt
├── services/
│   └── pizza.py
├── templates/
│   └── personalizacion.html
├── static/
│   ├── css/styles.css
│   ├── js/personalizacion.js
│   └── img/pizza.svg
└── tests/
    ├── unit/
    │   └── test_pizza.py
    └── integration/
        └── test_app.py
```

## Instalación

Requiere Python 3.10 o superior.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Ejecutar

```bash
python3 app.py
```

Abre http://127.0.0.1:5000. El carrito se guarda en SQLite dentro de `instance/` y se identifica por la sesión del navegador. Para conservar la sesión entre reinicios, configura la variable de entorno `SECRET_KEY` con una clave privada estable.

## Pruebas

```bash
python3 -B -m unittest discover -s tests -v
```

Las pruebas cubren opciones, cambios de precio, validación, rutas y separación de carritos por sesión.

## Precios

Los precios de ejemplo se definen en `services/pizza.py`. Personal cuesta $8, Mediana $12 y Familiar $18. Ambas masas están incluidas. Los extras tienen su propio precio y se suman al tamaño elegido. El servidor calcula el importe final al agregar la pizza.

## Estado TDD

Fase verde. Las pruebas unitarias originales pasan y se agregaron pruebas de integración para la aplicación.

---

## HU-02: Seguimiento de pedidos

# Artesanal - Personalizacion y seguimiento de pedidos

Aplicacion de pizzas desarrollada con Python y Flask.

## Historias implementadas

### HU-01 - Personalizacion de pizza

- Seleccion de tamano, masa e ingredientes extra.
- Cotizacion del precio en tiempo real.
- Carrito guardado por sesion en SQLite.
- Validacion de selecciones y extras.

### HU-02 - Seguimiento en tiempo real

- Consulta de pedidos por numero.
- Cuatro estados principales:
  - En preparacion
  - En horno
  - En camino
  - Entregado
- Actualizacion administrativa autorizada.
- Hora estimada y contador dinamico.

## Tecnologias

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript

## Instalacion

```powershell
python -m pip install -r requirements.txt
```

## Ejecucion

```powershell
python app.py
```

Abrir:

- Personalizacion y carrito: http://127.0.0.1:5000/
- Seguimiento: http://127.0.0.1:5000/seguimiento
- Administracion: http://127.0.0.1:5000/admin

Pedido de prueba: `1001`

Clave de demostracion: `cambiar-esta-clave`

Para configurar una clave distinta en PowerShell:

```powershell
$env:ADMIN_TOKEN="mi-clave-segura"
python app.py
```

## Pruebas

Pruebas de HU-02:

```powershell
python -B -m unittest discover -s test -p "*_test.py" -v
```

Pruebas de HU-01:

```powershell
python -B -m unittest discover -s tests -v
```
