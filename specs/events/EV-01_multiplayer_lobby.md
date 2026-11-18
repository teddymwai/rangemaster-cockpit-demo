# EV-01: Multiplayer Exercise Lobby Provisioning Specification

## 1. Objective
Test end-to-end multi-actor event provisioning, deterministic room reservation, and teardown cleanup.

## 2. Wire Contract
- **Endpoint:** `POST /api/v1/events/lobbies`
- **Method:** `POST`
- **Payload:** `{"name": "Exercise-Mock-01", "max_participants": 12, "scenario_id": "sc-009"}`
- **Expected Status:** `201 Created`
- **Teardown Contract:** `DELETE /api/v1/events/lobbies/{id}`

## 3. Test Steps
1. Authenticate with Instructor role credentials.
2. Submit lobby creation payload with valid parameters.
3. Assert event status transitions to `PROVISIONED`.
4. Register automated teardown hook ensuring zero orphan database records.
