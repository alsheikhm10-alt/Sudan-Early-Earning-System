# Sudan Early Warning System MVP

A clean MVP for a Sudan-focused disaster early warning system.

## Stack

- Backend: FastAPI
- Frontend: React + TypeScript + Vite
- Database: PostgreSQL + PostGIS
- Weather provider: Google Weather API abstraction with local demo fallback

## Features included

- Location management for Sudan states/localities
- Public alert listing
- Manual alert creation API
- Weather-based risk assessment endpoint
- Rule-based risk engine for flood, heat, wind and dust
- React dashboard with active alerts and risk map placeholder
- Docker Compose setup

## Quick start

```bash
docker compose up --build
```

Then seed Sudan locations:

```bash
docker compose exec backend python seed.py
```

Open:

- Frontend: http://localhost:5173
- Backend docs: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## Google Weather API

Add your API key in `backend/.env.example` or create a real `.env` file:

```env
GOOGLE_WEATHER_API_KEY=your_key_here
```

Without a key, the backend returns safe demo weather values so the MVP still works.

## Recommended next improvements

1. Add Leaflet or Mapbox state/locality polygons.
2. Add user authentication and admin role management.
3. Add SMS/WhatsApp/push notifications.
4. Add scheduled background jobs to assess locations every 1–3 hours.
5. Add official/manual alert approval workflows.
6. Add Arabic translations and RTL support.
7. Add field/community reports with verification.
