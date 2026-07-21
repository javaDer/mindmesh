.PHONY: install lint typecheck test-unit test-integration test verify dev-up dev-down gateway

install:
	uv sync

lint:
	uv run ruff check .

typecheck:
	uv run mypy

test-unit:
	uv run pytest tests/unit

test-integration:
	@echo "Integration suite scaffold: infrastructure-dependent tests are explicitly skipped until implemented."
	uv run pytest tests/integration

test:
	uv run pytest

verify: lint typecheck test

dev-up:
	docker compose up -d

dev-down:
	docker compose down

gateway:
	uv run uvicorn mindmesh_gateway.main:app --reload --host 127.0.0.1 --port 8000
