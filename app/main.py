from fastapi import FastAPI

from .routers import notes

app = FastAPI(title="Atreides Companion API")

app.include_router(notes.router)
