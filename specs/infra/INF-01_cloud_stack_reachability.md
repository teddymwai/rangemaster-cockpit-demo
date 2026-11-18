# INF-01: Cloud Infrastructure Stack Boot & L3 Reachability Specification

## 1. Objective
Provision multi-node virtual topology, establish tunnel connectivity, verify Layer 3 / Layer 4 reachability into isolated networks, and execute clean teardown.

## 2. Wire Contract
- **Endpoint:** `PUT /api/v1/infrastructure/stacks/CREATE`
- **Method:** `PUT`
- **Payload:** `{"template_id": "tpl_cyber_range_demo", "ttl_minutes": 30}`
- **Expected Status:** `202 Accepted`
- **Teardown Contract:** `PUT /api/v1/infrastructure/stacks/DELETE`

## 3. Test Steps
1. Request stack creation and poll status until `STATUS_ACTIVE`.
2. Establish test tunnel interface and verify ICMP ping reachability across gateway.
3. Validate TCP handshake against target service ports (22, 80, 443).
4. Issue delete stack command and assert complete release of virtual IP leases and volumes.
