# apps/api (FastAPI)

## Dev local (sem Docker)
Requisitos: Python 3.11+

1) Criar venv e instalar deps:
   - `python -m venv .venv`
   - `./.venv/Scripts/pip install -U pip`
   - `./.venv/Scripts/pip install -e .`
2) Rodar:
   - `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`

## Celery worker
`celery -A app.celery_app:celery worker -l INFO`

