from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    ForeignKeyConstraint,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class GameSession(Base):
    __tablename__ = "game_sessions"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))


class Player(Base):
    __tablename__ = "players"
    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(200))
    __table_args__ = (UniqueConstraint("session_id", "id"),)


class Faction(Base):
    __tablename__ = "factions"
    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"))
    player_id: Mapped[int] = mapped_column(Integer)
    name: Mapped[str] = mapped_column(String(32))
    __table_args__ = (UniqueConstraint("session_id", "name"), UniqueConstraint("session_id", "id"), ForeignKeyConstraint(["session_id", "player_id"], ["players.session_id", "players.id"]))


class Note(Base):
    __tablename__ = "notes"
    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(200))
    content: Mapped[str] = mapped_column(Text)


class TreacheryObservation(Base):
    __tablename__ = "treachery_observations"
    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"))
    faction_id: Mapped[int] = mapped_column(Integer)
    card_name: Mapped[str | None] = mapped_column(String(200))
    confidence: Mapped[str] = mapped_column(String(20))
    status: Mapped[str] = mapped_column(String(20))
    context: Mapped[str | None] = mapped_column(Text)
    __table_args__ = (ForeignKeyConstraint(["session_id", "faction_id"], ["factions.session_id", "factions.id"]),)


class TraitorObservation(Base):
    __tablename__ = "traitor_observations"
    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"))
    faction_id: Mapped[int] = mapped_column(Integer)
    leader_name: Mapped[str] = mapped_column(String(200))
    confidence: Mapped[str] = mapped_column(String(20))
    context: Mapped[str | None] = mapped_column(Text)
    __table_args__ = (ForeignKeyConstraint(["session_id", "faction_id"], ["factions.session_id", "factions.id"]),)


class SpiceObservation(Base):
    __tablename__ = "spice_deck_observations"
    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"))
    card_name: Mapped[str] = mapped_column(String(200))
    position: Mapped[int] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(String(20))
    context: Mapped[str | None] = mapped_column(Text)
    __table_args__ = (
        UniqueConstraint("session_id", "position"),
        Index("uq_spice_next_per_session", "session_id", unique=True, postgresql_where=text("status = 'next'")),
    )


class SpiceHolding(Base):
    __tablename__ = "spice_holdings"
    id: Mapped[int] = mapped_column(primary_key=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("game_sessions.id", ondelete="CASCADE"))
    faction_id: Mapped[int] = mapped_column(Integer)
    amount: Mapped[int | None] = mapped_column(Integer)
    context: Mapped[str | None] = mapped_column(Text)
    __table_args__ = (UniqueConstraint("session_id", "faction_id"), CheckConstraint("amount >= 0"), ForeignKeyConstraint(["session_id", "faction_id"], ["factions.session_id", "factions.id"]))
