# Tasks

## 1. Persistence and local setup

- [x] 1.1 Add PostgreSQL, SQLAlchemy, Alembic and any remaining testing dependencies, local Compose configuration with a persistent named database volume, and environment-based connection settings; verify dependencies install and data survives container restart.
- [ ] 1.2 Create relational models, constraints and initial migration for sessions, participants and observations; verify a fresh database migrates successfully.
- [ ] 1.3 Document local startup, migration, test setup and localhost-only use; verify the documented steps against a fresh database.

## 2. Sessions and participants

- [ ] 2.1 Implement session CRUD and cascade deletion; verify persistence, missing IDs and isolation with PostgreSQL-backed API tests.
- [ ] 2.2 Implement player and base-game faction assignment management, including multiple factions per player and reference protection; test duplicate assignments and referenced removals.

## 3. Notes and observations

- [ ] 3.1 Replace global placeholder notes and their tests with session-scoped note CRUD; test creation, correction, deletion and cross-session access.
- [ ] 3.2 Implement treachery and traitor observation CRUD, including confidence, unknown treachery card identities and corrections; test session ownership, amending an unknown card and invalid references.
- [ ] 3.3 Implement ordered Spice Deck observations and next-card status, including corrections and unknown status; test ordering, uniqueness, stale observations and persistence.
- [ ] 3.4 Implement faction spice holding retrieval and updates with unknown amounts; test zero, null, negative values and isolation.
- [ ] 3.5 Verify generated OpenAPI describes the session-scoped endpoints and request validation, including PATCH and error responses.

## 4. Glossary and integration

- [ ] 4.1 Add the base-game glossary and rulebook reference, and link it from the README; verify it covers phases, factions, card concepts, Harkonnen's extra card, and the distinction between holdings and deck observations.
- [ ] 4.2 Configure CI with a PostgreSQL service, apply migrations and run the pytest suite with the existing greater-than-80% coverage gate; verify the workflow configuration and PostgreSQL-backed suite pass.
- [ ] 4.3 Run the PostgreSQL-backed API suite, lint and type checks; verify data survives an application restart and report any failures.
