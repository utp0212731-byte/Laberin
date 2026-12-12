# almacen
Instalar Python 3.10 o superior. Abrir esta carpeta en VS Code. Ejecutar `python -m pip install -r requirements.txt` y `python app.py`. Abrir http://127.0.0.1:5000

## Informe básico
Objetivo: encontrar una ruta mínima en una cuadrícula de 7 x 10. A* usa f=g+h, con distancia Manhattan y costo unitario. La heurística es admisible y consistente. El algoritmo expande nodos por prioridad y reconstruye la ruta con padres. Pruebas: mapa libre, obstáculos, destino aislado. Limitación: no modela movimiento físico ni múltiples robots.
