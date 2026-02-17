---
description: Map then audit an API (Explorer → Auditor via Parent) — demo for subagent communication
---
Map the specified API project, then audit it using that map. Demonstrates subagent communication via Parent.

Arguments: $ARGUMENTS

**Step 1 — Explorer subagent:**
Launch api-explorer subagent to map the project. Get: route files → endpoints, DB session location, models/schemas, tests coverage. Output: file paths + max 8 bullets.

**Step 2 — Auditor subagent (using Explorer output):**
Pass the Explorer's map to api-quality-auditor subagent. Audit the same project for: status codes, HTTPException usage, missing tests, /health. Output: severity-ordered checklist with file paths.

**Step 3 — Combined report:**
Provide one report with:
1. Map (from Explorer)
2. Audit (from Auditor)
3. Top 3 recommendations (based on both)
