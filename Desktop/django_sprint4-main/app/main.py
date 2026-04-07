from fastapi import FastAPI

from app.api.router import router
from app.db.init_db import init_db


app = FastAPI(title="Blogicum API", version="0.1.0")
app.include_router(router)


@app.on_event("startup")
def on_startup() -> None:
    init_db()


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}

