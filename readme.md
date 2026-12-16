
# HU-02 - Seguimiento en tiempo real del pedido

## Descripción

Sistema de seguimiento de pedidos de pizza desarrollado con Python y Flask.

Permite a los clientes consultar el estado de sus pedidos y visualizar el avance de preparación y entrega.

## Historia de usuario

Como cliente que ya realizó un pedido, quiero ver el estado actual de mi orden para saber cuánto tiempo falta aproximadamente y estar atento cuando llegue el repartidor.

## Criterios de aceptación

1. Visualización de los cuatro estados principales:
   - En preparación
   - En horno
   - En camino
   - Entregado

2. Actualización automática del estado en menos de 10 segundos, sin recargar la página.

3. Visualización de una hora estimada de entrega dinámica.

## Tecnologías

- Python
- Flask
- SQLite
- HTML5
- CSS3
- JavaScript

## Instalación

Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

Ingresar al proyecto:

```bash
cd TiendaEnLineaAlpha
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Configurar una clave de administrador en PowerShell:

```powershell
$env:ADMIN_TOKEN="mi-clave-segura"
```

Ejecutar:

```bash
python app.py
```

Abrir en el navegador:

http://127.0.0.1:5000

Panel administrativo:

http://127.0.0.1:5000/admin

## Pedido de prueba

Número de pedido: 1001

Clave de demostración: cambiar-esta-clave

Si se configura ADMIN_TOKEN mediante una variable de entorno, se debe utilizar ese valor en el panel administrativo.

## Rama de desarrollo

feature/HU-02

## Historia implementada

HU-02: Seguimiento en tiempo real del pedido.
