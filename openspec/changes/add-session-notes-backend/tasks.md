# Tasks

## 1. Persistence and local setup

- [x] 1.1 Add PostgreSQL, SQLAlchemy, Alembic and any remaining testing dependencies, local Compose configuration with a persistent named database volume, and environment-based connection settings; verify dependencies install and data survives container restart.
- [x] 1.2 Create relational models, constraints and initial migration for sessions, participants and observations; verify a fresh database migrates successfully.
- [x] 1.3 Document local startup, migration, test setup and localhost-only use; verify the documented steps against a fresh database.

## 2. Sessions and participants

- [x] 2.1 Implement session CRUD and cascade deletion; verify persistence, missing IDs and isolation with PostgreSQL-backed API tests.
- [x] 2.2 Implement player and base-game faction assignment management, including multiple factions per player and reference protection; test duplicate assignments and referenced removals.

## 3. Notes and observations

- [x] 3.1 Replace global placeholder notes and their tests with session-scoped note CRUD; test creation, correction, deletion and cross-session access.
- [x] 3.2 Implement treachery and traitor observation CRUD, including confidence, unknown treachery card identities and corrections; test session ownership, amending an unknown card and invalid references.
- [x] 3.3 Implement ordered Spice Deck observations and next-card status, including corrections and unknown status; test ordering, uniqueness, stale observations and persistence.
- [x] 3.4 Implement faction spice holding retrieval and updates with unknown amounts; test zero, null, negative values and isolation.
- [x] 3.5 Verify generated OpenAPI describes the session-scoped endpoints and request validation, including PATCH and error responses.

## 4. Glossary and integration

- [x] 4.1 Add the base-game glossary and rulebook reference, and link it from the README; verify it covers phases, factions, card concepts, Harkonnen's extra card, and the distinction between holdings and deck observations.
- [x] 4.2 Configure CI with a PostgreSQL service, apply migrations and run the pytest suite with the existing greater-than-80% coverage gate; verify the workflow configuration and PostgreSQL-backed suite pass.
- [x] 4.3 Run the PostgreSQL-backed API suite, lint and type checks; verify data survives an application restart and report any failures.

## 5. Code review: organization and configuration

- [x] 5.1 Separate database base, connection and models into `app/db`, and group API schemas for sessions, participants, notes and observations under `app/schemas`; update imports and Alembic wiring, remove obsolete schemas, and verify existing API tests and migrations still work.
- [x] 5.2 Implement central environment and `.env` configuration shared with Compose, using single-source local PostgreSQL fields, safe URL construction, a separate test database and explicit deployment/test URL overrides; add `.env.example` and verify precedence, escaping and test isolation with meaningful tests.
- [x] 5.3 Document local and deployment configuration, test setup and existing PostgreSQL volume behavior; verify the documented setup and run Ruff, ty and the PostgreSQL-backed suite with the coverage gate.

## 6. API and testability review

- [x] 6.1 Support partial faction updates and align PATCH nullability with validation and OpenAPI; verify omitted, null and valid values with API and schema tests.
- [x] 6.2 Replace generated observation routes with explicit typed endpoints; verify existing observation behavior and OpenAPI tests pass.
- [x] 6.3 Move shared database dependencies, scoped lookups and transaction handling out of router modules; verify session isolation and API tests pass.
- [x] 6.4 Define typed nested session player and faction responses; verify their API and OpenAPI representations.
- [ ] 6.5 Split observation tests by behavior and inject isolated database sessions without mutating environment variables; run PostgreSQL-backed tests, Ruff, ty and coverage checks.
