# Proposal

## Why

The Atreides player needs a reliable way to record and correct information during a Dune game. The existing note endpoints are placeholders and do not persist data or distinguish games.

## What Changes

- Add persistent local game sessions, players and base-game factions.
- Add session-scoped free-form notes and editable observations of treachery cards, Spice Deck order, traitors and faction spice holdings.
- Support unknown and uncertain information and corrections without enforcing the game rules.
- Provide local PostgreSQL setup, API documentation, tests and a repository glossary for future work.
- **BREAKING** Replace the placeholder global notes API with session-scoped endpoints.

## Capabilities

### New Capabilities

- `game-sessions`: Manage local game sessions and their player and faction assignments.
- `session-observations`: Maintain session-scoped notes and structured game observations.
- `game-glossary`: Document base-game terminology and the application's recording concepts.

### Modified Capabilities

None.

## Impact

The FastAPI application, schemas and routes will change; PostgreSQL persistence, local database configuration and automated tests will be added. The future TypeScript frontend will consume the API. Authentication, hosting, frontend implementation and expansions are out of scope.
