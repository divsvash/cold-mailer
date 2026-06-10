# AI Recruiter

Personal AI recruiter optimised for callback and interview rates.

## Stack

| Layer | Tech |
|---|---|
| Backend | Python 3.13, FastAPI, SQLAlchemy 2 (async), pgvector, Celery |
| Frontend | Next.js 15, TypeScript, Tailwind, shadcn/ui |
| Infra | PostgreSQL 16, Redis 7, Docker Compose |

## Quick start

```bash
cp .env.example .env   # fill in secrets
make up                # builds + starts all services
make migrate           # runs Alembic migrations
```

- API docs: http://localhost:8000/api/docs
- App: http://localhost:3000

## Project layout

```
backend/app/
  api/v1/endpoints/   ← FastAPI routers (thin, no logic)
  services/           ← business logic lives here
  repositories/       ← all DB access (no raw SQL in services)
  models/             ← SQLAlchemy ORM models
  schemas/            ← Pydantic request/response DTOs
  workers/            ← Celery tasks
  core/               ← config, security, DI, exceptions

frontend/src/
  app/                ← Next.js App Router pages
  components/         ← ui/ (shadcn) + features/
  hooks/              ← React Query hooks per domain
  store/              ← Zustand slices
  types/              ← TypeScript interfaces (mirrors Pydantic schemas)
  lib/                ← api-client, utils, zod schemas
```

## Architecture rules

1. **Endpoints → Services → Repositories → DB.** No skipping layers.
2. Repositories own all SQLAlchemy queries. Services never import `AsyncSession` directly.
3. Pydantic schemas are the only thing that crosses the API boundary.
4. Every background task dispatched from a service via Celery; no `asyncio.create_task` in endpoints.
