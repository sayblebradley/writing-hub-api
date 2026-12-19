# Writing Hub API

Backend API project built with Flask, SQLAlchemy, and JWT authentication.

## Running with Docker Compose

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Build and start the web service and database:
   ```bash
   docker compose up --build -d
   ```
3. Run database migrations:
   ```bash
   docker compose exec web flask db upgrade
   ```
4. Verify health:
   ```bash
   curl -i http://localhost:8000/health
   ```
