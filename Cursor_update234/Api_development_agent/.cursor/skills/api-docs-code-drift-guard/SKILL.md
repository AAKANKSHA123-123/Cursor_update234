---
name: api-docs-code-drift-guard
description: Detects and reports drift between README claims (endpoints, features, status codes) and actual FastAPI implementation. Use when the user mentions README mismatch, documentation drift, endpoint list accuracy, or wants docs synchronized with code across FastAPI projects.
---

# API Docs ↔ Code Drift Guard

## When to use
- The user asks if README matches the API implementation.
- The user wants to standardize docs across multiple APIs.
- The user reports “README says X but API does Y”.

## Inputs to gather (ask if missing)
- Which project folder to check (e.g., `ecommerce_api`, `library_management_api`, `product_catalog_api`)
- Scope:
  - Endpoints only, or endpoints + feature claims (recommended)
  - One project or cross-project

## What to compare (must do)
- **README claims**
  - Endpoint list (method + path)
  - Feature bullets (e.g., “restores stock on cancellation”)
  - Status code expectations if mentioned
  - Docs URLs (`/docs`, `/redoc`) and health (`/health`) mentions
- **Code reality**
  - `app/main.py` routes (`@app.get(...)`) and included routers
  - `app/routes/*.py` router prefixes and decorators (`@router.get/post/put/delete`)
  - Any business logic that affects feature claims (e.g., stock restore, borrow/return)

## Drift detection rules (must follow)
1. **Missing endpoint**: README lists an endpoint that does not exist in code.
2. **Undocumented endpoint**: Code has an endpoint not present in README (if README is intended to be complete).
3. **Path mismatch**: Same intent but different path/prefix.
4. **Method mismatch**: README says GET but code is POST, etc.
5. **Feature mismatch**: README claims behavior that is not implemented (or is implemented differently).
6. **Status code mismatch**: README implies one behavior but code returns another (or tests assert otherwise).

## Output format (always)
Return a report with:

1) **Summary** (3–6 bullets)
2) **Drift table**
   - Claim (README line/section)
   - Reality (file + function)
   - Drift type (missing/undocumented/mismatch)
   - Impact (why it matters)
   - Fix options (update README vs update code)
3) **Recommended next action**
   - Option A: “Make README truthful” (doc-only changes)
   - Option B: “Make code match README” (code + tests)
4) **Test plan**
   - Commands (`pytest -v`, run server)
   - Quick manual checks (`/docs`, `/health`, sample curl if relevant)

## Example prompts (copy/paste)
- "Apply `api-docs-code-drift-guard` to `ecommerce_api`. Compare README endpoints/features vs FastAPI routes and business behavior. List critical drift first and suggest the cleanest fix."
- "Apply `api-docs-code-drift-guard` to all `_api` projects in this repo. Produce a cross-project drift report and a standard README endpoint template."

