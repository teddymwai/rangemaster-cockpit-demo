# Changelog & Architectural Release Lineage (`CHANGELOG.md`)

All notable architectural enhancements, security invariants, and public demonstration updates for **rangemaster-cockpit-demo** (`rangemaster-cockpit-public`) are documented in this file.

- **Release Nomenclature**: Strictly governed by the Ptarmigan (*Lagopus*) taxonomic specification ([`docs/releases/LAGOPUS_NOMENCLATURE_SPEC.md`](docs/releases/LAGOPUS_NOMENCLATURE_SPEC.md)).
- **Release Index**: Canonical tags, branches, and commit SHAs are synchronized in [`docs/RELEASE_REGISTER.md`](docs/RELEASE_REGISTER.md).
- **Promotion Workflow**: Staging-to-production validation gates are governed by [`docs/push2git.md`](docs/push2git.md).

---

## [v1.0.1 — 2026-12-02] Lagopus (Security Hardening, Safe DOM & Public Demo Release)

| Field | Value |
| :--- | :--- |
| **Taxonomic Identifier** | `Lagopus_v1.0.1` |
| **Stage / Branch** | `GA` (`beta/unstable-nightly` -> `staging` -> `main`) |
| **Primary Subsystems** | `mock_server.py`, `static/index.html`, `reference/sanitized/sample_auth_wire.har`, `tests/test_mock_server.py`, `docs/` |
| **Validation Status** | `python3 -m compileall -q lib mock_server.py tests` passed; `python3 -m unittest discover -s tests -v` passed; TedRedCraft Tier 1 (`pre-commit`) and Tier 2 (`pre-push`) passed with `0` confirmed findings. |

### Security & Governance Updates
- **Bounded Body Reads (`SEC-04`)**: Added `MAX_BODY_BYTES = 1_048_576` and HTTP `413` enforcement to `mock_server.py` (`_body()` / `do_POST()`), backed by `tests/test_mock_server.py`.
- **Safe DOM Mounting (`SEC-JS-INNER-HTML`) & Ecosystem Referrer**: Added the canonical `MORE FROM TEDCRAFT & EDULIS SSH` footer (`DOSSIER-RMC // ESSH`) to `static/index.html` and refactored all 5 `.innerHTML` sites to `document.createElement`, `textContent`, and `replaceChildren()`.
- **Sanitized Wire Archive (`SEC-HAR-UNSANITIZED`)**: Redacted the sample Authorization header to `[REDACTED]` and relocated the archive to `reference/sanitized/sample_auth_wire.har`.
- **Git & SDLC Hygiene**: Untracked committed `.DS_Store` artifacts, added `.gitignore` local harness exclusions, and synchronized `docs/push2git.md` and `docs/RELEASE_REGISTER.md`.

---

## Historical Releases (Paginated Archive)

<details>
<summary><strong>[v1.0.0 — 2026-11-18] Lagopus (Initial Sanitized Public Demonstration Edition)</strong></summary>

### Architectural Updates
- Initialized sanitized RangeMaster Cockpit public demonstration edition with zero-dependency `mock_server.py`, DAG resolver (`lib/catalog.py`), synthetic deployments (`mock-staging-alpha`, `synthetic-sandbox`, `demo-range-eu`), and interactive operator panel (`static/index.html`).

</details>
