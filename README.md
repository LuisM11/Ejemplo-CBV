# Sesión 13 – Ejemplo 4.2 (CBV listado y detalle)

Proyecto mínimo de Django para demostrar **Class-Based Views** con genéricas:
- `/ejemplo02/` → listado de libros usando `ListView`
- `/ejemplo02/<pk>/` → detalle de un libro usando `DetailView`

## Puesta en marcha
```bash
python3 -m venv env
source env/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Crea algunos objetos `Libro` y navega:
- http://127.0.0.1:8000/ejemplo02/
- http://127.0.0.1:8000/ejemplo02/1/
