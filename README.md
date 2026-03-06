# Monument API (Django REST)

API REST para gestionar monumentos de una ciudad.

## Tecnologias
- Python
- Django 6
- Django REST Framework
- Simple JWT
- django-filter
- SQLite

## Requisitos
- Python 3.13 (o compatible)
- Entorno virtual recomendado

## Instalacion
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

## Migraciones y arranque
```bash
python manage.py migrate
python manage.py runserver
```

## URLs principales
- Home: `http://127.0.0.1:8000/`
- API root: `http://127.0.0.1:8000/api/`
- Admin: `http://127.0.0.1:8000/admin/`
- Login navegador DRF: `http://127.0.0.1:8000/api-auth/login/`

## Endpoints
### Monumentos (CRUD)
- `GET /api/monuments`
- `GET /api/monuments/<id>`
- `POST /api/monuments`
- `PUT /api/monuments/<id>`
- `DELETE /api/monuments/<id>`

### JWT
- `POST /api/register`
- `POST /api/login`
- `POST /api/refresh`

El token generado en login incluye `username` y `email`.

## Filtros, orden y paginacion
- Paginacion por paginas (`PAGE_SIZE = 10`).
- Filtrado por nombre (contiene):
  - `GET /api/monuments?name=sagrada`
- Orden por cualquier campo:
  - `GET /api/monuments?ordering=city`
  - `GET /api/monuments?ordering=-year_built`

## Autenticacion
- `GET` de monumentos es publico.
- `POST`, `PUT` y `DELETE` requieren autenticacion.
- JWT por header:
```http
Authorization: Bearer <access_token>
```

## Ejemplos rapidos
### Login
```json
{
  "username": "pepito",
  "password": "pepito"
}
```

### Crear monumento
```json
{
  "name": "Sagrada Familia",
  "city": "Barcelona",
  "year_built": 1882,
  "height": 172.5,
  "is_unesco_heritage": true,
  "style": "MO"
}
```

Valores validos de `style`: `GO`, `RO`, `BA`, `NE`, `MO`, `OT`.
