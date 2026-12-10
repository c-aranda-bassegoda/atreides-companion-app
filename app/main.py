from fastapi import FastAPI

from .routers import notes, observations, participants, sessions

app = FastAPI(title="Atreides Companion API")

app.include_router(notes.router)
app.include_router(sessions.router)
app.include_router(participants.router)
app.include_router(observations.router)
