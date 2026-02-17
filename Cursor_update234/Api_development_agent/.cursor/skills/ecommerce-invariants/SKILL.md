---
name: ecommerce-invariants
description: Implements or reviews e-commerce order flows with strict invariants (stock management, totals, status transitions) and adds pytest coverage. Use when working in ecommerce_api or when the user mentions orders, order items, stock, cancellation, or totals.
---

# Ecommerce Invariants (Orders + Stock + Tests)

## When to use
- Any change involving **orders**, **order items**, **stock**, **cancel/delete**, or **total amount**.
- Any bug report like “stock went negative” / “cancel didn’t restore stock” / “total is wrong”.

## Core invariants (must not break)
1. **Stock never goes negative**
   - Creating/updating an order must validate available stock before decrement.
2. **Stock changes are reversible**
   - Cancelling/deleting an order restores stock exactly once.
3. **Order totals are consistent**
   - `total_amount` equals sum of order items (quantity × unit price) based on product price rules.
4. **Status transitions are explicit**
   - Define allowed transitions (e.g., `pending` → `cancelled`; disallow cancelling `delivered`).
5. **Idempotency rules are defined**
   - Cancelling an already-cancelled order should be either:
     - a no-op with a clear response, or
     - a 409/400 with clear detail
   Pick one behavior and test it.

## Workflow (do in this order)
1. **Map current behavior**
   - Locate where stock is decremented and restored
   - Identify order status enum/allowed values
2. **Implement change**
   - Keep stock adjustments in a single well-defined place (avoid duplicated logic)
   - Use `HTTPException` for business-rule failures with clear `detail`
3. **Add tests (minimum)**
   - Happy path for the new/changed endpoint
   - Insufficient stock (must fail, stock unchanged)
   - Not found (404)
   - Idempotency case (cancel twice / delete cancelled, depending on behavior)
4. **Run verification**
   - `pytest` passes
   - Quick manual check via docs (`/docs`) if requested

## Output format (always)
1. **Invariant impact summary** (what invariants are touched)
2. **Change plan by files** (paths + what changes)
3. **Test matrix** (table: scenario → expected status → expected stock change)
4. **Test plan** (commands)

## Example prompts (copy/paste)
### Add cancel endpoint
"Apply `ecommerce-invariants` in `ecommerce_api`. Add `PUT /orders/{id}/cancel` to cancel an order and restore stock. Include the minimum test matrix from the skill."

### Fix stock bug
"Apply `ecommerce-invariants` in `ecommerce_api`. Users report stock sometimes becomes negative when creating orders. Find the root cause and propose a fix + tests."

