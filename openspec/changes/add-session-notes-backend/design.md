# Design

## Context

FastAPI currently exposes two nonpersistent global note endpoints. There is no database or existing schema to migrate. See the proposal and capability specs for scope and requirements.

## Goals / Non-Goals

**Goals:** Provide an approachable local JSON API with durable, isolated session data and straightforward corrections.

**Non-Goals:** Implement a rules engine, authentication, deployment, realtime collaboration, expansion content or a frontend.

## Decisions

- Use PostgreSQL with SQLAlchemy and Alembic migrations and a local Docker Compose service with a persistent named database volume. A central configuration reader loads local `.env` values, with process environment taking precedence; Compose and Python use the same local PostgreSQL fields to avoid duplicating credentials. Construct URLs safely from those fields, using a distinct test database name; allow a complete `DATABASE_URL` override for deployment and an explicit test URL override for tests. Provide a committed example with local-only values and document existing-volume behavior. SQLite would simplify setup but PostgreSQL is the selected database.
- Separate database base, connection and SQLAlchemy models into an `app/db` package; group Pydantic API schemas by sessions, participants, notes and observations under `app/schemas`. Routers remain responsible for HTTP endpoints. Update Alembic and test imports, remove the obsolete placeholder schemas, and preserve the existing API and database schema.
- Use explicit typed observation endpoints with shared neutral dependencies and persistence helpers rather than route factories or cross-router imports. PATCH schemas distinguish omitted fields from nullable fields, and session details use typed nested response schemas. Support injected database sessions and behavior-focused isolated tests. Indexes and pagination are deferred.
- Store sessions, players, faction assignments, notes and typed observations in relational tables with foreign keys. A separate assignment entity allows one player to control multiple factions. Enforce one assignment per faction per session, and preserve isolation in all lookups. Deleting a session cascades; reject participant removal when referenced until observations are corrected or removed. This avoids silently destroying recorded knowledge.
- Expose REST resources under `/sessions/{session_id}`: `players`, `factions`, `notes`, `treachery-observations`, `spice-deck-observations`, `traitor-observations` and `spice-holdings`. Use POST for creation, GET for lists and individual resources, PATCH for corrections and DELETE for removal. Holdings use a faction-keyed GET and PUT. Return 201 on creation, 204 on deletion, 404 for absent or cross-session resources, and 422 for invalid input. Replace the placeholder global `/notes` routes.
- Model notes as title and content; treachery observations as nullable card name, faction, confidence (`known`, `suspected`, `unknown`), status (`held`, `played`, `unknown`) and optional context; traitor observations as leader name, leader faction, confidence and optional context. An unknown card identity can be stored without a name and corrected later, including for Harkonnen's extra card. Card and leader names are editable text to avoid incorrectly rejecting valid observations. Faction choices are limited to the six base-game factions.
- Model spice observations with editable card name, integer sequence position, status (`next`, `revealed`, `unknown`) and optional context. Sort by position then ID; require unique positions and at most one `next` per session. A correction can update the fields; a player can mark entries unknown after a shuffle. No deck order is inferred automatically. A nullable nonnegative integer for spice holdings distinguishes unknown from zero.
- Use Pydantic validation and OpenAPI documentation. Restrict changes to supplied PATCH fields, including explicit nulls where permitted. Database constraints complement API validation. Use pytest and pytest-cov for unit and integration tests, with PostgreSQL for persistence and relational behavior rather than a different database engine. CI runs the suite against a PostgreSQL service and enforces application coverage strictly above 80%; replace the placeholder endpoint tests as those endpoints are replaced.
- Tests verify current supported behavior against requirements. Do not use snapshots to test configuration, write tests solely to assert that removed functionality is absent, or compare behavior with the former implementation. Cover meaningful inputs, outcomes and error cases of functionality that remains supported.
- Write `docs/glossary.md` with rulebook references, covering the base-game phases, factions and information-relevant abilities as well as card and application terms. This is project context, not a rules database or public API.

## Risks / Trade-offs

- Local PostgreSQL adds setup work → provide Compose and clear startup, migration and test instructions.
- Observed knowledge can become outdated → editable statuses and unknown values prevent treating it as game truth.
- No authentication protects data → bind the local service to localhost and document that it is not intended for network exposure.
- Free-text card and leader names permit typos → correction endpoints allow repair; catalog validation can be added later.

## Migration Plan

Create the initial database migration, start PostgreSQL, apply migrations and launch the API. There is no persisted legacy data. To roll back, stop the application and revert code; retain the database volume unless the user chooses to remove it.
