# NexusERP

NexusERP is a multi-tenant enterprise resource planning
platform designed for small and medium-sized businesses.

## Project Objectives

- Centralise business operations.
- Manage inventory, sales and purchasing.
- Provide financial reporting and business analytics.
- Implement secure organisation-level access control.
- Maintain reliable and auditable business records.

## Technology Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Alembic
- Redis
- Celery

### Frontend
- React
- TypeScript
- Vite
- Tailwind CSS

### Infrastructure
- Docker
- Nginx
- GitHub Actions

## Architecture

NexusERP uses a modular monolithic architecture with
separate frontend and backend applications.

## Development Status

Current version: v0.1.0

### Implemented

- FastAPI backend application.
- React and TypeScript frontend.
- Environment-based configuration.
- Versioned REST API.
- Application health endpoint.
- Frontend system status dashboard.
- PostgreSQL and Redis containers.
- Docker Compose development environment.
- Automated API tests.

### Getting Started

1. Install Docker Desktop.
2. Copy `.env.example` to `.env`.
3. Run `docker compose up -d --build`.
4. Open http://localhost:5173.

### API Documentation

- Swagger: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Next Milestone

Database infrastructure, SQLAlchemy models,
Alembic migrations and database readiness checks.


## Disclaimer

NexusERP is a software engineering portfolio project.
It is not currently certified for production financial,
accounting or regulatory compliance.
