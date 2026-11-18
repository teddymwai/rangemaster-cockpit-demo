"""
RangeMaster Cockpit Public Demonstration Edition
Canonical Test Suite Manifest & DAG Catalog Resolver
Zero-emoji compliant.
"""

from typing import Dict, List, Any

SUITES: Dict[str, Dict[str, Any]] = {
    "AUTH-01": {
        "code": "AUTH-01",
        "title": "Session Lifecycle & Token Exchange",
        "portal": "app",
        "domain": "Authentication & Identity",
        "mutates_state": False,
        "destructive": False,
        "depends_on": [],
        "spec_path": "specs/auth/AUTH-01_session_lifecycle.md",
        "estimated_duration_s": 4.5,
        "contract": "GET /api/v1/auth/session"
    },
    "CAT-01": {
        "code": "CAT-01",
        "title": "Asset Catalog Ingestion & Search",
        "portal": "app",
        "domain": "Catalogs & Repositories",
        "mutates_state": False,
        "destructive": False,
        "depends_on": ["AUTH-01"],
        "spec_path": "specs/catalog/CAT-01_asset_catalog_search.md",
        "estimated_duration_s": 6.2,
        "contract": "GET /api/v1/assets/library"
    },
    "EV-01": {
        "code": "EV-01",
        "title": "Multiplayer Exercise Lobby Provisioning",
        "portal": "app",
        "domain": "Drills & Multi-Actor Events",
        "mutates_state": True,
        "destructive": False,
        "depends_on": ["AUTH-01"],
        "spec_path": "specs/events/EV-01_multiplayer_lobby.md",
        "estimated_duration_s": 8.1,
        "contract": "POST /api/v1/events/lobbies"
    },
    "TM-01": {
        "code": "TM-01",
        "title": "Team Lifecycle & Captaincy Transfer",
        "portal": "app",
        "domain": "Teams & Access Roles",
        "mutates_state": True,
        "destructive": False,
        "depends_on": ["AUTH-01"],
        "spec_path": "specs/teams/TM-01_team_lifecycle.md",
        "estimated_duration_s": 7.4,
        "contract": "POST /api/v1/teams/{id}/transfer"
    },
    "INF-01": {
        "code": "INF-01",
        "title": "Cloud Infrastructure Stack Boot & L3 Reachability",
        "portal": "scenariocomposer",
        "domain": "Cloud Infrastructure & Stacks",
        "mutates_state": True,
        "destructive": True,
        "depends_on": ["AUTH-01"],
        "spec_path": "specs/infra/INF-01_cloud_stack_reachability.md",
        "estimated_duration_s": 14.8,
        "contract": "PUT /api/v1/infrastructure/stacks/CREATE"
    },
    "HAR-01": {
        "code": "HAR-01",
        "title": "Wire Archive OpenAPI Contract Enforcement",
        "portal": "admin",
        "domain": "Wire Verification & Compliance",
        "mutates_state": False,
        "destructive": False,
        "depends_on": ["CAT-01"],
        "spec_path": "specs/auth/AUTH-01_session_lifecycle.md",
        "estimated_duration_s": 3.9,
        "contract": "HAR Schema Validation"
    },
    "OP-01": {
        "code": "OP-01",
        "title": "Physical Hypervisor Console Handshake",
        "portal": "bay",
        "domain": "Operator Bay Manual Gates",
        "mutates_state": False,
        "destructive": False,
        "depends_on": [],
        "spec_path": "specs/infra/INF-01_cloud_stack_reachability.md",
        "estimated_duration_s": 5.0,
        "contract": "VNC WebSocket Handshake"
    }
}

def get_catalog() -> Dict[str, Any]:
    return {"suites": SUITES}

def resolve_dag_plan(selected_codes: List[str]) -> List[str]:
    resolved = []
    visited = set()

    def visit(code: str):
        if code in visited or code not in SUITES:
            return
        visited.add(code)
        for dep in SUITES[code].get("depends_on", []):
            visit(dep)
        resolved.append(code)

    for code in selected_codes:
        visit(code)
    return resolved
