run:
	poetry install
	alembic upgrade head
	fastapi dev src/main.py