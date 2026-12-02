#!/usr/bin/env python3
"""
RangeMaster Cockpit Public Demonstration Mock Server
Self-contained Python standard library server providing simulated API contracts
and serving the Operator Panel web application.
Zero external dependencies required.
Zero-emoji compliant.
"""

import sys
import json
import time
import socketserver
import urllib.parse
from http.server import SimpleHTTPRequestHandler
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
CONFIG_DIR = BASE_DIR / "config"
FIXTURES_DIR = BASE_DIR / "fixtures"
MAX_BODY_BYTES = 1_048_576  # 1 MB


class PayloadTooLargeError(ValueError):
    """Raised when an HTTP request body exceeds MAX_BODY_BYTES."""

# Load synthetic deployments
try:
    with open(CONFIG_DIR / "deployments.json", "r", encoding="utf-8") as f:
        DEPLOYMENTS = json.load(f).get("deployments", {})
except Exception:
    DEPLOYMENTS = {
        "mock-staging-alpha": {"description": "Synthetic Staging Cluster Alpha", "read_only": False},
        "synthetic-sandbox": {"description": "Isolated Container Developer Sandbox", "read_only": False},
        "demo-range-eu": {"description": "European Regional Range (Read-Only)", "read_only": True}
    }

# Import catalog
sys.path.insert(0, str(BASE_DIR))
from lib.catalog import SUITES, get_catalog, resolve_dag_plan

# Active simulated run state
ACTIVE_RUN = None

class RangeMasterHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def log_message(self, fmt, *args):
        # Quiet default console access logger
        sys.stderr.write(f"[MockServer] {args[0]} - {args[1]}\n")

    def _json(self, status: int, payload: any):
        raw = json.dumps(payload, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-Panel-Token")
        self.end_headers()
        self.wfile.write(raw)

    def _body(self) -> dict:
        try:
            length = int(self.headers.get("Content-Length", 0))
        except ValueError:
            return {}
        if length <= 0:
            return {}
        if length > MAX_BODY_BYTES:
            raise PayloadTooLargeError(f"Request body exceeds {MAX_BODY_BYTES} bytes")
        raw = self.rfile.read(min(length, MAX_BODY_BYTES))
        try:
            return json.loads(raw.decode("utf-8"))
        except Exception:
            return {}

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, X-Panel-Token")
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        qs = urllib.parse.parse_qs(parsed.query)

        if path == "/api/deployments":
            deps = [
                {
                    "key": k,
                    "label": f"{k} ({v.get('description', '')})",
                    "production": bool(v.get("read_only", False)),
                    "read_only": bool(v.get("read_only", False)),
                    "active": (k == "mock-staging-alpha")
                }
                for k, v in DEPLOYMENTS.items()
            ]
            return self._json(200, {"deployments": deps, "default": "mock-staging-alpha"})

        if path == "/api/catalog":
            dep = qs.get("dep", ["mock-staging-alpha"])[0]
            cat = get_catalog()
            is_prod = DEPLOYMENTS.get(dep, {}).get("read_only", False)
            suites_data = {}
            for code, s in cat["suites"].items():
                suites_data[code] = {
                    **s,
                    "locked_out": is_prod and (s.get("mutates_state") or s.get("destructive")),
                    "latest_verdict": {
                        "status": "passed",
                        "duration_ms": int(s.get("estimated_duration_s", 5) * 1000),
                        "timestamp": "2026-11-18T20:00:00Z"
                    }
                }
            return self._json(200, {"suites": suites_data, "deployment": dep})

        if path == "/api/plan":
            selected = qs.get("suites", [])
            if selected and isinstance(selected, list):
                if len(selected) == 1 and "," in selected[0]:
                    selected = selected[0].split(",")
            if not selected:
                selected = list(SUITES.keys())
            plan = resolve_dag_plan(selected)
            return self._json(200, {
                "selected": selected,
                "dag_plan": plan,
                "auto_included": [c for c in plan if c not in selected],
                "total_estimated_seconds": sum(SUITES[c]["estimated_duration_s"] for c in plan if c in SUITES)
            })

        if path == "/api/runs":
            return self._json(200, {
                "runs": [
                    {
                        "run_id": "run_demo_20261118_200000",
                        "status": "passed",
                        "passed": 6,
                        "failed": 0,
                        "skipped": 0,
                        "duration_s": 48.0,
                        "started_at": "2026-11-18T20:00:00Z"
                    }
                ]
            })

        if path == "/api/events":
            since = int(qs.get("since", [0])[0])
            events_file = FIXTURES_DIR / "events" / "events.jsonl"
            matched = []
            if events_file.exists():
                with open(events_file, "r", encoding="utf-8") as f:
                    for line in f:
                        if not line.strip():
                            continue
                        rec = json.loads(line)
                        if rec.get("seq", 0) > since:
                            matched.append(rec)
            return self._json(200, {"events": matched, "has_more": False})

        # Static file fallback
        return super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path
        try:
            body = self._body()
        except PayloadTooLargeError as exc:
            return self._json(413, {"error": str(exc)})

        if path == "/api/runs":
            selected = body.get("suites", list(SUITES.keys()))
            plan = resolve_dag_plan(selected)
            run_id = f"run_{int(time.time())}"
            return self._json(201, {
                "run_id": run_id,
                "status": "started",
                "dag_plan": plan,
                "message": f"Simulated run launched across {len(plan)} suites"
            })

        if path == "/api/control":
            action = body.get("action", "pause")
            return self._json(200, {"status": "ok", "action": action, "message": f"Action {action} acknowledged"})

        return self._json(404, {"error": "Endpoint not found"})

def main():
    port = 8787
    server_address = ("127.0.0.1", port)
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(server_address, RangeMasterHandler) as httpd:
        print(f"[RangeMaster Public Demo] Mock Server listening at http://127.0.0.1:{port}")
        print("[RangeMaster Public Demo] Serving Operator Panel with synthetic datasets.")
        print("[RangeMaster Public Demo] Press Ctrl+C to terminate.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n[RangeMaster Public Demo] Server terminated cleanly.")

if __name__ == "__main__":
    main()
