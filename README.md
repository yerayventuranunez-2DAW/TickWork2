# TickWork

Control automático de la jornada laboral con beacons BLE y antenas ESP32.

## Tecnologías
- Backend: Python + Django
- Frontend: React + Tailwind CSS
- Base de datos: PostgreSQL
- Contenedores: Docker + Docker Compose

## Puesta en marcha
1. `cp .env.example .env` y rellenar las variables.
2. `docker compose up --build`
3. `docker compose exec backend python manage.py createsuperuser`

## Accesos
- Frontend: http://localhost:5173
- Admin Django: http://localhost:8000/admin

## Ramas
- `main`: versión estable
- `backend`: Django + PostgreSQL
- `frontend`: React + Tailwind
