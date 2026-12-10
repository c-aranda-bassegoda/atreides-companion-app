from typing import Literal

from pydantic import MISSING, BaseModel, ConfigDict, Field

Confidence = Literal["known", "suspected", "unknown"]


TreacheryStatus = Literal["held", "played", "unknown"]


SpiceStatus = Literal["next", "revealed", "unknown"]


class TreacheryInput(BaseModel):
    faction_id: int
    card_name: str | None = Field(default=None, min_length=1, max_length=200)
    confidence: Confidence
    status: TreacheryStatus
    context: str | None = None


class TreacheryUpdate(BaseModel):
    faction_id: int | MISSING = MISSING
    card_name: str | None | MISSING = Field(
        default=MISSING, min_length=1, max_length=200
    )
    confidence: Confidence | MISSING = MISSING
    status: TreacheryStatus | MISSING = MISSING
    context: str | None | MISSING = MISSING


class TreacheryOutput(TreacheryInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int


class TraitorInput(BaseModel):
    faction_id: int
    leader_name: str = Field(min_length=1, max_length=200)
    confidence: Confidence
    context: str | None = None


class TraitorUpdate(BaseModel):
    faction_id: int | MISSING = MISSING
    leader_name: str | MISSING = Field(default=MISSING, min_length=1, max_length=200)
    confidence: Confidence | MISSING = MISSING
    context: str | None | MISSING = MISSING


class TraitorOutput(TraitorInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int


class SpiceInput(BaseModel):
    card_name: str = Field(min_length=1, max_length=200)
    position: int = Field(ge=0)
    status: SpiceStatus
    context: str | None = None


class SpiceUpdate(BaseModel):
    card_name: str | MISSING = Field(default=MISSING, min_length=1, max_length=200)
    position: int | MISSING = Field(default=MISSING, ge=0)
    status: SpiceStatus | MISSING = MISSING
    context: str | None | MISSING = MISSING


class SpiceOutput(SpiceInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int


class HoldingInput(BaseModel):
    amount: int | None = Field(ge=0)
    context: str | None = None


class HoldingOutput(HoldingInput):
    model_config = ConfigDict(from_attributes=True)
    id: int
    session_id: int
    faction_id: int
