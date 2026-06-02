# Software Requirements Specification: Sudan Early Warning System MVP

## Purpose
The system warns users and administrators when weather-related hazards approach selected locations in Sudan.

## MVP Scope
- Sudan coverage only.
- Weather-based risk assessment using Google Weather API or demo fallback.
- Rule-based early warning thresholds.
- Public dashboard.
- Admin/manual alerts through API.
- User subscriptions data model.

## User Roles
1. Public user: views alerts and dashboard.
2. Subscriber: registers for location-based alerts.
3. Admin: creates manual alerts and reviews system risks.

## Functional Requirements
- The system shall store Sudan locations with coordinates.
- The system shall retrieve weather data for selected locations.
- The system shall classify risk into green, yellow, orange and red.
- The system shall create alerts based on weather risk.
- The system shall allow manual alert creation.
- The system shall list active public alerts.
- The system shall store subscription preferences.

## Non-Functional Requirements
- Mobile responsive frontend.
- API-first backend.
- PostgreSQL database with PostGIS enabled.
- Environment-based configuration.
- Dockerized local development.

## Future Requirements
- SMS/WhatsApp/push notifications.
- Map polygons and flood-prone zones.
- Arabic and English UI.
- Scheduled background jobs.
- Admin authentication.
- Community reports and verification.
