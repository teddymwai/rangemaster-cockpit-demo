# TM-01: Team Lifecycle & Captaincy Transfer Specification

## 1. Objective
Verify multi-actor permission boundaries, team roster adjustments, and cryptographic owner transfers across 3 concurrent actors.

## 2. Wire Contract
- **Endpoint:** `POST /api/v1/teams/{id}/transfer`
- **Method:** `POST`
- **Payload:** `{"target_user_id": "usr_actor_02"}`
- **Expected Status:** `200 OK`

## 3. Test Steps
1. Initialize three isolated browser contexts (Actor 1: Owner, Actor 2: Member, Actor 3: Invitee).
2. Execute team formation and invite confirmation.
3. Transfer captaincy from Actor 1 to Actor 2.
4. Assert Actor 1 permissions are immediately demoted to standard member.
