from fastapi import FastAPI

from app.config import settings

app = FastAPI(title=settings.project_name)


@app.get("/health")
def health():
    return {"status": "ok"}

