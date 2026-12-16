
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
v
## 13. Validaciones del sistema

Se consideran las siguientes pruebas para verificar el funcionamiento de la aplicación:

- Verificar que se pueda consultar un pedido existente.
- Comprobar que se muestre un mensaje cuando el pedido no exista.
- Validar que los cuatro estados del pedido se visualicen correctamente.
- Comprobar que los cambios de estado se reflejen automáticamente.
- Verificar que la hora estimada de entrega se actualice.
- Comprobar que no se permita actualizar un pedido sin autorización.

## 14. Mantenimiento del proyecto

El código se encuentra organizado en módulos para facilitar su mantenimiento y futuras modificaciones.

Cada componente tiene una responsabilidad específica dentro del sistema de seguimiento de pedidos.

