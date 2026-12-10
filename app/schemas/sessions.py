from pydantic import MISSING, BaseModel, ConfigDict, Field

from .participants import FactionName


class SessionInput(BaseModel):
    name: str = Field(min_length=1, max_length=200)


class SessionOutput(SessionInput):
    model_config = ConfigDict(from_attributes=True)
    id: int


class SessionUpdate(BaseModel):
    name: str | MISSING = Field(default=MISSING, min_length=1, max_length=200)


class SessionPlayer(BaseModel):
    id: int
    name: str


class SessionFaction(BaseModel):
    id: int
    name: FactionName
    player_id: int


class SessionDetail(SessionOutput):
    players: list[SessionPlayer]
    factions: list[SessionFaction]
