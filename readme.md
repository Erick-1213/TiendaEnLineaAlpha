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
