# RangeMaster Cockpit (Public Demonstration Edition)

> **High-Assurance QA Verification, Wire Contract Enforcement & Cloud Infrastructure Test Harness**

---

## 1. Executive Summary & Provenance

**RangeMaster Cockpit** is an enterprise-grade automated verification platform and operator console engineered to validate distributed cyber simulation portals, multi-tenant RBAC policies, and cloud infrastructure pipelines.

In complex platforms supporting hundreds of concurrent organizations, traditional testing methods—such as surface-level DOM assertions—are insufficient. They fail to catch subtle REST schema mutations, timing drifts, asynchronous teardown deadlocks, and silent backend regressions.

RangeMaster Cockpit was designed to solve this by enforcing:
1. **Wire-Contract Verification:** Comparing live browser network interactions against certified HTTP Archive (HAR) Golden Baselines.
2. **Deterministic Mutation Safeguards:** Preventing inadvertent database or infrastructure mutations during read-only test passes.
3. **Directed Acyclic Graph (DAG) Resolution:** Automatically resolving and sequencing test suite dependencies.
4. **Interactive Operator Command Deck:** Providing an Apple HIG-compliant, dual-pane operator panel for manual and unattended test orchestration.

---

## 2. Sanitized Public Demonstration Boundary

> [!IMPORTANT]
> **Intellectual Property & Sanitization Safeguards**
> This repository is a sanitized public demonstration edition. All proprietary internal microservice routes, customer tenant domains, OpenStack network credentials, and confidential test datasets have been completely decoupled and replaced with:
> - **Synthetic Deployments:** `mock-staging-alpha`, `synthetic-sandbox`, `demo-range-eu`.
> - **RFC-Compliant Mock Wire Contracts:** Generic REST paths (`/api/v1/auth/session`, `/api/v1/assets/library`, `/api/v1/events/lobbies`, `/api/v1/teams/{id}`).
> - **Synthetic Datasets:** Scrubbed HTTP Archive (HAR) files, pre-recorded execution events (`events.jsonl`), and catalog fixtures.
> - **Interactive In-Browser Simulation:** A zero-backend client-side mock mode that allows engineers to experience the full operator console directly in any modern browser.

---

## 3. Core Architecture

```
  [ Live Browser Interactions / CI Runners ]
                     │
                     ▼
       [ HAR Wire Capture Engine ]
                     │
       ┌─────────────┴─────────────┐
       ▼                           ▼
[ Wire Contract Guard ]   [ Safety Mutation Guard ]
 (OpenAPI 3.1 Check)       (Prevents Leakage)
       │                           │
       └─────────────┬─────────────┘
                     ▼
      [ CloudTemplate Stack Provisioner ]
   (OpenStack API + OpenVPN L3/L4 Verification)
```

### Key Capabilities
- **Deterministic Dependency Graph (DAG):** Suites declare prerequisites (e.g. `CAT-01` requires `AUTH-01`). The engine automatically resolves execution sequences and validates prerequisite readiness.
- **Dual Operating Mode Operator Panel:** The web console connects to the local Python harness via REST API or operates 100% offline via embedded client-side mock fixtures.
- **Apple HIG Ergonomics:** Built according to the Apple Human Interface Guidelines and TedCraft UI Mantra: 44px capsule action buttons, high-contrast Dark Obsidian and Champagne Gold palettes, and clean monospace telemetry.

---

## 4. Repository Structure

```text
rangemaster-cockpit-public/
├── README.md                      # Public Architecture & Operations Guide
├── LICENSE                        # Open-source license
├── mock_server.py                 # Zero-dependency Python mock server
├── config/
│   ├── deployments.json           # Synthetic environment registry
│   ├── config.json                # Runtime thresholds & mock domains
│   └── requirements.txt           # Test harness dependencies
├── specs/                         # Abstracted test specifications
│   ├── auth/AUTH-01_session_lifecycle.md
│   ├── catalog/CAT-01_asset_catalog_search.md
│   ├── events/EV-01_multiplayer_lobby.md
│   ├── teams/TM-01_team_lifecycle.md
│   └── infra/INF-01_cloud_stack_reachability.md
├── fixtures/                      # Synthetic test datasets
│   └── events/events.jsonl        # Recorded DAG execution stream
├── reference/
│   └── sanitized/
│       └── sample_auth_wire.har   # Scrubbed HTTP Archive
├── lib/
│   └── catalog.py                 # Canonical manifest & DAG resolver
├── tests/
│   └── test_mock_server.py        # Mock server contract & SEC-04 tests
└── static/
    └── index.html                 # RangeMaster Cockpit Web Operator Console
```

---

## 5. Quickstart Guide

### Option 1: Run the Interactive Web Console Directly (Zero Backend)
You can test the Operator Panel immediately in any modern web browser without running any servers:
```bash
# Simply open static/index.html in your browser
open static/index.html
```
Click **Run selected DAG suites** to watch the simulated test execution stream, inspect the live Step Matrix, and explore portal tabs.

### Option 2: Run with the Local Python Mock Server
The repository includes a standalone Python standard library server providing full REST endpoints (`/api/catalog`, `/api/plan`, `/api/runs`, `/api/events`):

```bash
# Python 3.8+ (Zero external dependencies)
python3 mock_server.py
```
Then navigate to `http://127.0.0.1:8787` in your browser.

---

## 6. Live Online Reference

Experience the live interactive demonstration hosted on the TedCraft portfolio:
- **Interactive Live Demo:** [https://tedcraft.dev/demo/rangemaster-cockpit/](https://tedcraft.dev/demo/rangemaster-cockpit/)
- **Case Study Analysis:** [https://tedcraft.dev/works/rangemaster-cockpit](https://tedcraft.dev/works/rangemaster-cockpit)
