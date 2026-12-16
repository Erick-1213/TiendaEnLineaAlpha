# Tienda en línea — HU-01

Personalización de pizza por tamaño, masa e ingredientes adicionales.

## Estructura

```text
TiendaEnLineaAlpha/
├── app.py
├── database.py
├── requirements.txt
├── services/
│   ├── __init__.py
│   └── pizza.py
├── templates/
│   └── personalizacion.html
├── static/
│   ├── css/
│   │   └── styles.css
│   └── js/
│       └── personalizacion.js
├── tests/
│   └── unit/
│       └── test_pizza.py
└── README.md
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

## Pruebas

```bash
python3 -B -m unittest discover -s tests -v
```

## Estado TDD

Fase roja. Las pruebas describen el comportamiento esperado. La lógica y la interfaz de personalización se completarán en la fase verde.
