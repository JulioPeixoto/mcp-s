dev:
	uv run fastapi dev src/main.py --reload --port 8001 .venv

install uv:
	pip install -U pip && pip install uv

format:
	uv run isort --profile black .
	uv run black .