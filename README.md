# Artesanal — HU-04 (RED)

Vista previa de la interfaz web del repartidor y pruebas unitarias que deben fallar antes de escribir la lógica.

## Ejecutar pruebas (PowerShell)

```powershell
python -m unittest discover -s tests -v
```

Resultado esperado: 9 pruebas con fallos (FAIL), sin errores de importación.

## Abrir la interfaz de demostración

```powershell
python -m pip install -r requirements.txt
python app.py
```

Abrir http://127.0.0.1:5000/repartidor

Los datos mostrados son ficticios y estáticos. Los botones muestran que las acciones están pendientes. No se asignan pedidos, no se modifica ningún estado, no se abre un mapa real y no se realizan cobros en esta fase. No hay persistencia todavía.

## Integración

Esta es una copia autónoma para la rama feature/HU-04. Si app.py, database.py o requirements.txt ya contienen código de otras historias, conservarlo y fusionar las rutas/dependencias en lugar de sobrescribirlo. La estructura y Flask se proponen a partir de la captura del equipo. Las pruebas unitarias no sustituyen las pruebas de integración y de interfaz.

## Git

Comprobar la rama con `git branch --show-current`. Guardar la fase RED:
```powershell
git add .
git commit -m "RED: pruebas HU-04 y maqueta Artesanal"
git push origin feature/HU-04
```
