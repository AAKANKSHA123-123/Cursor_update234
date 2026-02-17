---
name: api-quality-gate
description: Reviews or extends FastAPI CRUD APIs for correctness and consistency (status codes, HTTPException usage, /health, SQLAlchemy session wiring, schema validation, and pytest coverage). Use when the user asks to audit quality, review an API, improve tests, or ensure conventions are followed.
---

# API Quality Gate (FastAPI + SQLAlchemy + Pydantic + pytest)

## When to use
- The user asks to **review**, **audit**, **standardize**, or **improve** an existing API project.
- The user adds/modifies endpoints and wants “make sure it follows our conventions”.

## Inputs to gather (ask if missing)
- Which project folder? (e.g., `ecommerce_api`, `product_catalog_api`, `library_management_api`)
- Which scope?
  - All endpoints, or a specific resource (e.g., orders only)
  - Quick check vs thorough check

## Quality checklist (must follow)
1. **Project structure**
   - `app/main.py`, `app/database.py`, `app/models/`, `app/schemas/`, `app/routes/`, `tests/`, `requirements.txt`, `README.md`
   - `/health` endpoint exists and is simple/stable
2. **API correctness**
   - REST conventions: correct verbs and path naming
   - Correct status codes (`201` on create, `404` not found, `422` validation errors via Pydantic)
   - Consistent error handling using `HTTPException` with meaningful `detail`
3. **Data layer**
   - SQLAlchemy models are consistent with schemas
   - DB session lifecycle is safe (no global session misuse)
4. **Schemas**
   - Request vs response models are separated (no leaking internal fields)
   - Types and constraints match the README / intended behavior
5. **Tests (pytest)**
   - Every endpoint has at least one happy-path test
   - Add at least one key failure-path test (e.g., 404, invalid payload, constraint violation)
   - Tests are deterministic and do not depend on test order
6. **Docs**
   - README has: setup, run, test, and docs URLs

## Output format (always)
Return a report with:
1. **Summary** (3–6 bullets)
2. **Findings**
   - 🔴 Critical (must fix)
   - 🟡 Important (should fix)
   - 🟢 Nice-to-have
   Each finding must include: file path(s) + why it matters + recommended change.
3. **Test plan**
   - Exact commands to run
   - What “good” looks like

## Example prompts (copy/paste)
### Quality audit
"Apply `api-quality-gate` to `ecommerce_api`. Do a thorough check and list critical issues first. Include a test plan."

### After a change
"I added a new endpoint in `library_management_api`. Apply `api-quality-gate` for just borrowing routes and tell me what tests/status codes are missing."

