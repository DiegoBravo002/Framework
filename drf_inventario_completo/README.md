# API de Inventario con Django REST Framework

Este proyecto implementa una **mini API de inventario** utilizando **Django** y **Django REST Framework (DRF)**.
El backend expone recursos para:

- Categorías de productos (`/api/categories/`)
- Productos (`/api/products/`)
- Actualización de stock (`/api/stocks/<id>/` mediante `PATCH`)

El proyecto está pensado como evidencia académica para el informe:

> *Desarrollo de una API de Inventario utilizando Django REST Framework*

## 1. Requisitos

- Python 3.10+
- `pip`
- Entorno virtual recomendado

## 2. Instalación

```bash
# Clonar o descomprimir el proyecto
cd drf_inventario_completo

# Crear entorno virtual
python -m venv .venv
.venv\Scripts\activate   # En Windows

# Instalar dependencias
pip install -r requirements.txt
```

## 3. Migraciones y superusuario

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

## 4. Ejecutar el servidor de desarrollo

```bash
python manage.py runserver
```

Visita en el navegador:

- `http://127.0.0.1:8000/` → mensaje raíz de la API
- `http://127.0.0.1:8000/api/categories/`
- `http://127.0.0.1:8000/api/products/`
- `http://127.0.0.1:8000/api/stocks/1/` (PATCH con JSON `{"stock": 50}`)

## 5. Evidencias sugeridas para el informe

Capturas que puedes tomar:

1. Terminal con `python manage.py runserver` en ejecución.
2. Navegador en `http://127.0.0.1:8000/` mostrando el mensaje de la API.
3. Interfaz navegable de DRF en `/api/categories/`.
4. Interfaz navegable de DRF en `/api/products/`.
5. Prueba de actualización de stock en `/api/stocks/<id>/`.

Guarda estas imágenes en `docs/figs/` y enlázalas desde el archivo LaTeX.
