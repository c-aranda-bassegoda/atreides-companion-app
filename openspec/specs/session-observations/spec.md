# session-observations Specification

## Purpose

Enable an Atreides player to record and correct knowledge gathered during a game.

## Requirements

### Requirement: Free-form notes
The API SHALL create, list, retrieve, update and delete titled free-form notes within a session.

#### Scenario: Amend a note
- **WHEN** a note's content is updated
- **THEN** a subsequent retrieval returns the revised content

### Requirement: Treachery observations
The API SHALL support creating, retrieving, updating and deleting session-scoped treachery card observations with an optional card name, associated faction, confidence and status.

#### Scenario: Correct a card observation
- **WHEN** a player amends a suspected card's name, faction or status
- **THEN** the amended observation is returned on retrieval

#### Scenario: Unknown card identity
- **WHEN** a player records that Harkonnen holds a card whose identity is unknown
- **THEN** the observation is stored without a card name and can later be amended with its identity

### Requirement: Spice Deck observations
The API SHALL support ordered Spice Deck observations, including card identity, position, status and optional context, with create, retrieve, update and delete operations.

#### Scenario: Record and amend the next card
- **WHEN** a player records the next card and then corrects its identity
- **THEN** the ordered observations show the corrected card as next

#### Scenario: Knowledge becomes stale
- **WHEN** the player marks an observation as no longer known to be next
- **THEN** it remains retrievable with its revised status and is not reported as the known next card

### Requirement: Traitor observations
The API SHALL support creating, retrieving, updating and deleting traitor observations identifying a leader and associated faction, with optional context and confidence.

#### Scenario: Correct a traitor observation
- **WHEN** a player edits a traitor observation
- **THEN** the corrected information is returned on retrieval

### Requirement: Spice holdings
The API SHALL store the latest recorded spice holding for each session faction, allowing an unknown amount and optional context, and permit updates and retrieval.

#### Scenario: Update a holding
- **WHEN** a faction's recorded holding is changed from an amount to unknown
- **THEN** retrieval reports unknown rather than zero

### Requirement: Session isolation
The API SHALL scope observations to their owning session and reject references to participants outside that session.

#### Scenario: Cross-session access
- **WHEN** a client requests or changes an observation through a different session
- **THEN** the API returns 404 and does not expose or alter that observation

### Requirement: Durable and validated changes
The API SHALL persist accepted observation changes and reject invalid inputs without changing stored data.

#### Scenario: Invalid holding
- **WHEN** a client submits a negative spice amount
- **THEN** the API rejects the request and preserves the existing holding

#### Scenario: Restart
- **WHEN** the service restarts after an observation is amended
- **THEN** retrieval returns the amended observation
