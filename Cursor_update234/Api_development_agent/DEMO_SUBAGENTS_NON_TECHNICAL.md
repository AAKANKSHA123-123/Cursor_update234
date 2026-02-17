# Subagent Demo for Non-Technical Users

**Goal:** Show how AI assistants delegate work to specialists and pass results between them—without any code.

---

## Simple Use Cases (Your 3 APIs)

| API | Real-World Analogy | Key Feature |
|-----|--------------------|-------------|
| **E-commerce** | Online store (products, orders, cart) | When you order 2 widgets, warehouse stock drops. If you cancel, stock goes back up. |
| **Product Catalog** | Product lookup (browse what's in stock) | Simple search: list products by name, price, category. |
| **Library** | Check-out / return books | Member borrows a book → available copies drop. Member returns → copies go back. |

These systems all track **inventory** (stock, copies) and **transactions** (orders, borrows). No coding needed to understand that.

---

## What Are Subagents? (Plain English)

Think of it like a **team**:

- **You** = The person asking for help
- **Parent Agent** = The manager who coordinates
- **Subagents** = Specialists (Explorer, Auditor, etc.)

The manager doesn't do everything. They **delegate** to specialists, collect their answers, and **pass info** to the next specialist when needed.

---

## How Subagent Communication Works

```
YOU
  │  "I need a report on our e-commerce system"
  ▼
PARENT AGENT (Manager)
  │
  ├──► SUBAGENT 1 (Explorer): "Map the system—what exists, where are things?"
  │         │
  │         └──► Returns: "Here's the map: products, orders, stock logic here..."
  │
  │  Parent receives map
  │
  ├──► SUBAGENT 2 (Auditor): "Given this map, check quality—what's missing, what's risky?"
  │         │
  │         └──► Returns: "Here's the audit: 3 critical issues, 2 suggestions..."
  │
  │  Parent combines both reports
  │
  └──► YOU: "Here's your full report: map + audit."
```

**Key point:** Subagent 2 does **not** talk directly to Subagent 1. The **Parent** gets Subagent 1's output and gives it to Subagent 2. All communication goes through the Parent.

---

## Live Demo Script (5–7 min)

### Step 1 — Introduce the use case (1 min)

> "We have three systems: an online store, a product catalog, and a library. We want to know: *What's in them, and are they built well?* Instead of one assistant doing everything, we'll use a manager who delegates to two specialists."

### Step 2 — Run the Explorer (2 min)

**Say:** "We ask the manager to send the Explorer to map our e-commerce system."

**Prompt to type (or use command):**
> Launch the api-explorer subagent to map `ecommerce_api`: list what it does (products, orders, stock), where stock goes up and down. Return only 6–8 bullets.

**Show:** The Explorer returns a short bullet list—no long reports, no code. Just: "products here, orders here, stock decreases when you order, stock restores when you cancel."

### Step 3 — Run the Auditor (using the map) (2 min)

**Say:** "Now we ask the manager to send the Auditor, and *give it the Explorer's map* so it knows what to check."

**Prompt to type:**
> Using the map from the Explorer, launch the api-quality-auditor subagent to audit `ecommerce_api`. Check: correct status codes, error handling, missing tests, health check. Return a severity-ordered checklist.

**Show:** The Auditor returns a checklist (Critical, High, Medium, Low). The Parent had the map, so the Auditor could focus on quality—no re-exploration.

### Step 4 — Show the "automated" flow (2 min)

**Say:** "We can automate this. One command does both: map first, then audit using that map."

**Use command:** `map-and-audit-api` with argument `ecommerce_api`

**Show:** Parent runs Explorer → gets map → runs Auditor with map → returns combined report. No manual handoff.

---

## What Non-Technical Users Take Away

1. **Delegation** — One AI coordinates; specialists do focused work.
2. **Communication via Parent** — Specialists don't talk to each other; the Parent passes information.
3. **Automation** — A single request can trigger map → audit in sequence.
4. **Real-world analogy** — Like a manager delegating to analysts and passing reports between them.

---

## One-Liner Prompts (Copy-Paste Ready)

| Goal | Prompt |
|------|--------|
| Map e-commerce | Launch api-explorer subagent to map `ecommerce_api`. List products, orders, stock behavior. Return 6–8 bullets. |
| Map library | Launch api-explorer subagent to map `library_management_api`. List books, members, borrow/return. Return 6–8 bullets. |
| Map product catalog | Launch api-explorer subagent to map `product_catalog_api`. List products and categories. Return 4–6 bullets. |
| Audit e-commerce | Launch api-quality-auditor subagent to audit `ecommerce_api`. Return severity-ordered checklist. |
| Map + Audit (automated) | Use `map-and-audit-api ecommerce_api` command |
