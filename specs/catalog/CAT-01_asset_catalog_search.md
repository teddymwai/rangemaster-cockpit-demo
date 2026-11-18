# CAT-01: Asset Catalog Ingestion & Search Specification

## 1. Objective
Validate asset library querying, full-text keyword indexing, and schema fidelity under simulated load.

## 2. Wire Contract
- **Endpoint:** `GET /api/v1/assets/library`
- **Query Parameters:** `q=threat&limit=20&offset=0`
- **Expected Status:** `200 OK`
- **Schema Validation:** OpenAPI 3.1 CatalogListDTO

## 3. Test Steps
1. Ingest test fixture catalog containing 50 mock scenarios.
2. Query keyword filter with positive match; assert returned payload length.
3. Query negative keyword filter; assert deterministic empty array (`[]`) with HTTP 200.
4. Verify response latency remains under SLA threshold (P95 < 250ms).
