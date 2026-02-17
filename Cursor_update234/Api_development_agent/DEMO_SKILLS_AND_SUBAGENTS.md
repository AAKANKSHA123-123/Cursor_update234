# Demo: Skills + Subagents (extends Rules + Commands)

This repo already has:
- **Rule**: `.cursor/rules/api-development-agent.mdc`
- **Command**: `.cursor/commands/new-fastapi-api.md`

This demo adds:
- **Skills**: reusable workflows in `.cursor/skills/*/SKILL.md`
- **Subagents**: delegated “research helpers” for fast repo mapping / audits

---

## Layman mapping (one-liners)
- **Rules**: “House rules the AI must follow” (tech stack, structure, tests).
- **Commands**: “Reusable button prompts” (scaffold a new project quickly).
- **Skills**: “Training/playbooks” (how to do recurring multi-step work reliably).
- **Subagents**: “Delegate a focused job to a helper and get a summary back.”

---

## What to show in the demo (10–12 minutes)

### Part A — Rule + Command (2–3 min)
1. Show `.cursor/rules/api-development-agent.mdc` (stack + structure + tests).
2. Run the command `new-fastapi-api` with arguments, e.g.:
   - `todo_api with CRUD endpoints and tests`
3. Point out: consistent structure appears without re-explaining requirements.

### Part B — Skill (4–5 min)
Pick a task that is NOT “scaffold a new API”. Use an existing project:
- `ecommerce_api` (best: has invariants like stock restore)
- `library_management_api` (borrow/return flows)
- `product_catalog_api` (simple CRUD + validation)

Use a skill-driven prompt (copy/paste):
- **E-commerce invariants change**
  - "Apply `ecommerce-invariants` in `ecommerce_api`. Add `PUT /orders/{id}/cancel` to cancel an order and restore stock. Include the test matrix."

What to call out:
- Skill forces a **workflow** (map behavior → implement → test matrix → verify).
- Rules alone enforce stack/structure, but a skill enforces **domain-specific correctness** and a **repeatable checklist**.

### Part C — Subagent (3–4 min)
Use a subagent for fast discovery, then make a confident plan.

Copy/paste subagent prompt:
- "Launch an explore subagent to map `ecommerce_api`: list endpoints per route file, where DB session is created, and where stock is decremented/restored. Return only file paths + 8 bullets."

Then (main agent) ask:
- "Based on that map, where exactly should cancel logic live and what tests are mandatory?"

What to call out:
- Subagent does “search + summarize” quickly so the main agent doesn’t thrash.
- Great for onboarding, refactors, and audits.

---

## Subagent prompt library (ready-to-use)

### 1) Map any API project
"Launch an explore subagent to map `<project>`. Output: (1) route files → endpoints list, (2) DB session creation location, (3) models/schemas layout, (4) tests coverage overview. Return only file paths + bullets."

### 2) Quality audit (pairs with `api-quality-gate`)
"Launch an explore subagent to audit `<project>` for: status codes, HTTPException usage, missing tests, and `/health`. Return a severity-ordered checklist with file paths."

### 3) Cross-project consistency audit
"Launch an explore subagent to compare `product_catalog_api`, `ecommerce_api`, and `library_management_api` for route naming, schema naming, error patterns, and tests structure. Return a diff-style summary + recommendations."

---

## Skills available (project)
- `api-quality-gate`: review/audit conventions and test coverage
- `ecommerce-invariants`: order/stock/totals correctness + mandatory test matrix

---

## Non-technical demo (subagent communication)

For non-technical audiences: **[DEMO_SUBAGENTS_NON_TECHNICAL.md](DEMO_SUBAGENTS_NON_TECHNICAL.md)**

Simple use cases: e-commerce (order → stock down; cancel → stock up), product catalog (browse products), library (borrow → copies down; return → copies up).

Uses `map-and-audit-api` command to show Explorer → Auditor flow via Parent.

