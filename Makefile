.PHONY: up down build test lint migrate

up:
	docker compose up --build

down:
	docker compose down

build:
	docker compose build

test:
	cd backend && pytest tests/ -v

lint:
	cd backend && ruff check . && mypy app/
	cd frontend && npm run lint

migrate:
	cd backend && alembic upgrade head

seed:
	cd backend && python scripts/seed.py
