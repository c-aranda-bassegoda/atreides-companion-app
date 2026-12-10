from enum import StrEnum

from pydantic import MISSING, BaseModel, ConfigDict, Field


class FactionName(StrEnum):
    atreides = "atreides"
    harkonnen = "harkonnen"
    emperor = "emperor"
    fremen = "fremen"
    bene_gesserit = "bene_gesserit"
    spacing_guild = "spacing_guild"


class PlayerInput(BaseModel):
    name: str = Field(min_length=1, max_length=200)


class PlayerOutput(PlayerInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int


class PlayerUpdate(BaseModel):
    name: str | MISSING = Field(default=MISSING, min_length=1, max_length=200)


class FactionInput(BaseModel):
    name: FactionName
    player_id: int


class FactionUpdate(BaseModel):
    name: FactionName | MISSING = MISSING
    player_id: int | MISSING = MISSING


class FactionOutput(FactionInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int
