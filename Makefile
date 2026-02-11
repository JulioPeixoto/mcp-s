dev:
	uv run uvicorn src.main:app --reload --port 8001 --reload-exclude .venv

install uv:
	pip install -U pip && pip install uv

format:
	uv run isort --profile black .
	uv run black .