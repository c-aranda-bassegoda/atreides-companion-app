# game-sessions Specification

## Purpose

Provide persistent, separate records for each local Dune game and its participants.

## Requirements

### Requirement: Manage game sessions
The API SHALL create, list, retrieve, update and delete game sessions with a name and stable identifier.

#### Scenario: Retrieve a saved session
- **WHEN** a session is created and the service is restarted
- **THEN** the session is available by its identifier and in the session list

#### Scenario: Unknown session
- **WHEN** a client requests a nonexistent session
- **THEN** the API returns 404

### Requirement: Manage participants
The API SHALL allow a session to assign, retrieve, amend and remove player names and base-game factions, allowing a player to control multiple factions.

#### Scenario: Assign factions
- **WHEN** a player is assigned two distinct base-game factions
- **THEN** both assignments are returned with the session

#### Scenario: Duplicate faction
- **WHEN** the same faction is assigned twice in a session
- **THEN** the API rejects the assignment and leaves existing data unchanged

### Requirement: Session deletion
The API SHALL remove a session's dependent records when that session is deleted.

#### Scenario: Delete a session
- **WHEN** a session is deleted
- **THEN** its participants and observations are no longer retrievable and other sessions remain unchanged
