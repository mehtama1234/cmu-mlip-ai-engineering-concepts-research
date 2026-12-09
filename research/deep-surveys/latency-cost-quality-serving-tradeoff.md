# Deep Survey: Latency, Cost, and Quality Serving Tradeoff

## Provenance & Inspection Scope
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `Serving under load, latency, cost, and production tradeoffs`).
- **Prior Concept Packet:** `analysis/why-ladder/latency-cost-quality-serving-tradeoff.json` (`id: course_concept:mlip-serving-tradeoffs`, `fundamental_limit: waiting_or_movement`).
- **Verification Lab:** `labs/lab05_latency_cost_quality_serving_tradeoff.py`.

## 1. Core Mechanism & Why-Ladder Analysis
Why do production teams frequently ship a smaller, slightly less accurate model—or a cascaded router—instead of running the leaderboard winner on every request?

1. **What changed:** Production deployment benchmarks tail latency, dollars per thousand requests, and model quality jointly—using caching, routing, and distillation to meet service budgets.
2. **Why it helps:** A model that is 1% more accurate offline but 10x slower or 20x costlier breaks user interaction loops and unit economics in live traffic.
3. **Why that matters (`waiting_or_movement`):** Real products operate under strict human waiting budgets and unit-cost ceilings; exceeding them turns an accurate model into an unusable product.
4. **Simple picture:** A gourmet chef who takes four hours to make a slightly tastier burger losing every hungry lunch customer to a clean kitchen that serves a great burger in five minutes.
5. **Disproof test:** In an offline overnight batch job with zero interactive wait limit and tiny volume, trading 10x latency for +1% accuracy can be completely rational.

## 2. Deterministic Verification Evidence (`labs/lab05_latency_cost_quality_serving_tradeoff.py`)
In `labs/lab05_latency_cost_quality_serving_tradeoff.py` (`1,000` queries, `75%` easy / `25%` hard, SLA `mean_latency <= 260 ms`, `cost <= $0.80 / 1k`, `accuracy >= 0.90`):
- **Small-only (`0%` escalation):** `25.0 ms` mean latency and `$0.05 / 1k`, but fails quality at `0.822` accuracy.
- **Giant-only (`100%` escalation):** `0.971` accuracy, but blows both budgets (`925.0 ms` p99/mean, `$2.55 / 1k`).
- **Cascaded router feasible window & crossover:** Escalating `20%`–`25%` of hardest queries meets all three constraints (`0.931`–`0.936` accuracy, `205`–`250 ms` mean latency, `$0.55`–`$0.675 / 1k`). At the **30% escalation crossover**, mean latency hits `295.0 ms` and breaches the SLA budget.

## 3. Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Serving under load, latency, cost, and production tradeoffs` (`raw-material/sources/cmu-mlip-s2026-home.html`).
- **Scope Boundary:** Cascaded routing requires a cheap difficulty/confidence signal up front; if routing itself is slow or miscalibrated, savings vanish.
