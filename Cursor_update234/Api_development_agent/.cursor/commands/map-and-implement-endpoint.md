---
description: Map API then implement endpoint (Explorer → Implementer via Parent)
---
Map the specified API project, then implement the requested endpoint using the map and test plan. Demonstrates Explorer → Implementer flow via Parent.

Arguments: $ARGUMENTS (format: `<project> <endpoint_spec>`, e.g. `ecommerce_api PUT /orders/{id}/cancel`)

**Step 1 — Explorer subagent:**
Launch api-explorer subagent to map the project. Get: route files → endpoints, DB session location, models/schemas, tests coverage. Output: file paths + max 8 bullets.

**Step 2 — Minimal test plan (from map):**
Using the Explorer's map, propose:
- Safest route file for this endpoint
- Minimal test cases (success, 404, invariants)
- Any domain rules (e.g. stock restore, totals consistency)

**Step 3 — Implementer subagent:**
Pass the Explorer's map + minimal test plan + endpoint spec to api-implementer subagent. The Implementer will:
- Add the endpoint in the correct route file
- Add tests per the minimal test plan
- Preserve existing patterns and invariants

**Step 4 — Result:**
Confirm: endpoint implemented, tests added, invariants handled.
