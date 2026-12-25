# Cascaded Routing Balances Waiting Time, Unit Cost, and Accuracy Budgets

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `Serving under load, latency, cost, and production tradeoffs`).
- **Prior Concept Packet:** `analysis/why-ladder/latency-cost-quality-serving-tradeoff.json` (`id: course_concept:mlip-serving-tradeoffs`, `fundamental_limit: waiting_or_movement`).
- **Verification Lab:** `labs/lab05_latency_cost_quality_serving_tradeoff.py`

## Why Do Production Teams Often Ship Smaller Models or Routers Instead of the Top Leaderboard Model?

A model that scores `1%` higher offline but runs `10x` slower or costs `20x` more per request breaks interactive user loops and unit economics in live service. Production systems must satisfy waiting-time, cost, and quality limits at the same time.

1. **What changed:** Production teams measure tail waiting time, dollars per thousand requests, and accuracy together—using caching, difficulty routing, and smaller-model training to fit service budgets.
2. **Why it helps:** Routing easy requests to a fast cheap model and escalating only hard requests to a large model keeps average wait time and cost low while meeting quality targets.
3. **Why that matters (`waiting_or_movement`):** Live products operate under strict human waiting limits and per-request cost ceilings; exceeding either makes an accurate model unusable.
4. **Concrete picture:** A lunch stand that takes two hours to plate a slightly tastier sandwich loses every hungry customer to a counter that serves a solid sandwich in three minutes.
5. **Disproof test:** In an offline overnight batch job with no interactive wait limit and small request volume, trading `10x` wait time for `+1%` accuracy can be completely rational.

## Deterministic Verification Evidence (`labs/lab05_latency_cost_quality_serving_tradeoff.py`)
In `labs/lab05_latency_cost_quality_serving_tradeoff.py` (`1,000` queries, `75%` easy / `25%` hard, budget `mean_latency <= 260 ms`, `cost <= $0.80 / 1k`, `accuracy >= 0.90`):
- **Small-only (`0%` escalation):** `25.0 ms` mean wait and `$0.05 / 1k`, but fails quality at `0.822` accuracy.
- **Giant-only (`100%` escalation):** `0.971` accuracy, but breaks both budgets (`925.0 ms` p99/mean wait, `$2.55 / 1k`).
- **Cascaded router feasible window & crossover:** Escalating `20%`–`25%` of the hardest queries meets all three limits (`0.931`–`0.936` accuracy, `205`–`250 ms` mean wait, `$0.55`–`$0.675 / 1k`). At the **30% escalation crossover**, mean wait hits `295.0 ms` and breaks the wait budget.

## Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Serving under load, latency, cost, and production tradeoffs` (`raw-material/sources/cmu-mlip-s2026-home.html`).
- **Scope Boundary:** Cascaded routing needs a cheap difficulty or confidence signal up front; if routing itself is slow or poorly calibrated, the savings disappear.
