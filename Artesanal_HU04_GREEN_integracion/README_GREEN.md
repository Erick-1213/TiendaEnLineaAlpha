# Artesanal - HU-04: GREEN de integración

Esta actualización conserva las nueve pruebas unitarias y las cuatro de integración que ya están en la rama feature/HU-04. No reemplaza services/repartidor.py ni tests. Extraer en la raíz del proyecto.

Si hay un app.py combinado con otras historias, **no reemplazarlo**. Registrar el nuevo Blueprint en la aplicación Flask existente:

```python
from services.repartidor_web import repartidor_bp
app.register_blueprint(repartidor_bp)
```

No registrar dos veces el Blueprint. Si ya hay una ruta /repartidor, eliminar la versión anterior del panel antes de registrar el Blueprint. La ruta / y database.py de otras historias se mantienen.

La versión autónoma incluida utiliza pedidos ficticios en la configuración de Flask; no implementa almacenamiento persistente ni autenticación de repartidores. No usar con datos reales. Los cambios se pierden al reiniciar el servidor. Se requiere acordar el esquema de pedidos con HU-02 y HU-03 para una integración real.

## Comprobar

```powershell
python -m unittest discover -s tests -v
python app.py
```

Abrir http://127.0.0.1:5000/repartidor. Probar tomar uno de los dos pedidos listos, abrir el enlace de mapa, y marcar un pedido en camino como entregado. Debe aparecer la hora en el historial. El pedido en preparación no se lista.

La actualización fue revisada estáticamente, pero Flask no estaba disponible en el entorno de generación. Confirmar que las trece pruebas pasan localmente antes de guardar GREEN.
