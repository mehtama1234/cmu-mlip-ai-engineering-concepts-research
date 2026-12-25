---

<!-- Slide 1 -->

Core Thesis · Slide 01

# High Offline Accuracy Fails in Live Service Without System Guards

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`)

## Why Do Models That Score Near 100% Offline Break Quietly After Launch?

A trained model only maps numbers to guesses; production engineering is the surrounding system that keeps inputs consistent, bounds mistakes, watches live drift, and fits human wait and cost budgets across 6 core mechanisms in CMU MLiP Spring 2026.

- **Silent Input Drift & Skew:** Duplicate live feature code drops accuracy from `1.0` to `0.196` with zero software errors (`lab01`), while live drift drops accuracy to `0.64` even when offline tests say `1.0` (`lab02`).
- **Inevitable Errors & Blind Spots:** Even a `97%` accurate SQL model emits `295` destructive queries per `10,000` requests (`lab04`), and closed-loop filtering observes `0` samples from a blocked subgroup (`lab03`).
- **Budgets & Hidden Slices:** Running the giant model on every query blows wait (`925.0 ms`) and cost (`$2.55 / 1k`) budgets (`lab05`), while global averages hide `45%` error on a `5%` minority slice (`lab06`).

---

<!-- Slide 2 -->

Production Realities & Limits · Slide 02

## Four Production Realities and Five Limits Govern Every Live System

Every technical safeguard in CMU MLIP: AI Engineering in Production traces back to a concrete physical or data constraint.

- **1. Models Never Flag Wrong Input Meaning (`lab01`, `information`):** Shifting units or timezones silently outputs wrong guesses without raising an exception.
- **2. Frozen Test Sets Cannot See Tomorrow (`lab02`, `lab06`, `sample_support`):** Static test snapshots miss live drift and let common easy cases drown out small user slices.
- **3. Gatekeepers Hide Their Own Mistakes (`lab03`, `feedback_or_delay`):** Logging outcomes only on approved actions locks in early filtering errors.
- **4. Probabilistic Accuracy Never Reaches 100% (`lab04`, `boundary_constraint`):** Rare errors always happen at scale, so deterministic code must block irreversible harm.
- **5. Human Wait and Cost Ceilings (`lab05`, `waiting_or_movement`):** Live products must meet wait-time and unit-cost limits alongside quality.

---

<!-- Slide 3 -->

Mechanism 01 · Shared Feature Code · Slide 03

## Shared Feature Code Stops Silent Live Accuracy Collapse (19.6% → 100.0%)

Why does a model fail quietly on day one when offline tests scored `100%`?

### Exact Mechanism (`information`)
- Offline batch Python/SQL scripts and live Java/Go/C++ services often compute the same features differently (missing defaults, timezone rounding, unit conversions).
- Executing **one shared, versioned transformation** with point-in-time joins in both training and serving eliminates code skew.

### Verified Result (`lab01_training_serving_skew.py`)
- **Skewed live path (`500` events):** Accuracy drops to `0.196` (`19.6%`) with **zero** runtime exceptions.
- **Shared transform:** Catches all `500` parity mismatches and restores `1.0` (`100.0%`) accuracy.
- **Disproof Test:** Replay logged raw live inputs through the offline training pipeline; any mismatch exposes active skew.

---

<!-- Slide 4 -->

Mechanism 02 · Drift Telemetry · Slide 04

## Live Input and Outcome Telemetry Catches Drift Missed by Static Tests

Why do models that pass every pre-launch test degrade after launch?

### Exact Mechanism (`sample_support`)
- Offline test sets are frozen historical snapshots; once live, user groups, prices, and real-world label rules change continuously.
- Combining **incoming feature-shift checks** with **delayed ground-truth outcome checks** catches degradation early before bad guesses compound.

### Verified Result (`lab02_concept_and_data_drift_monitoring.py`)
- **Static offline test:** Remains at `1.0` (`100.0%`), giving zero warning.
- **Live drifted stream:** Accuracy drops to `0.64` (`64.0%`) as input mean shifts by `0.327`, triggering `drift_alert_triggered: true`.
- **Scope Boundary:** Input alerts alone can fire on harmless seasonal shifts, so they must be paired with delayed outcome checks.

---

<!-- Slide 5 -->

Mechanism 03 · Exploration Holdouts · Slide 05

## Small Random Holdouts Break Closed-Loop Selection Blind Spots

Why does retraining on live outcomes lock in early model mistakes?

### Exact Mechanism (`feedback_or_delay`)
- When a model approves loans, ranks items, or screens applicants, outcomes are recorded only for approved choices—hiding every rejected group.
- Reserving a **small randomized exploration slice** measures how rejected options actually perform.

### Verified Result (`lab03_feedback_loops_and_selection_bias.py`)
- **Closed-loop retraining:** Observes `0` samples from subgroup B (`closed_loop_subgroup_b_observed: 0`), locking out a profitable group permanently.
- **10% exploration holdout:** Observes `57` subgroup B samples and recovers an estimated `0.789` (`78.9%`) positive rate.
- **Scope Boundary:** High-stakes settings (lending, hiring, healthcare) must tightly bound exploration or use external audits.

---

<!-- Slide 6 -->

Mechanism 04 · Deterministic Wrappers · Slide 06

## Deterministic Wrappers Contain Inevitable Model Mistakes (295 → 0)

Why can we never rely on model accuracy alone for product safety?

### Exact Mechanism (`boundary_constraint`)
- Probabilistic models always make mistakes at scale (`99%` accuracy = `10,000` errors per million requests).
- Wrapping models as untrusted parts inside **deterministic rule checks, allowlists, circuit breakers, and safe fallbacks** bounds the blast radius.

### Verified Result (`lab04_system_level_guardrails_around_unreliable_models.py`)
- **Unguarded `97%`-accurate SQL model (`10,000` requests):** Executes `295` destructive queries.
- **Read-only allowlist wrapper:** Blocks `100%` of destructive writes (`guarded_destructive_execs: 0`) and triggers `295` safe fallbacks.
- **Disproof Test:** Injecting a harmful model output must trigger a safe fallback rather than corrupting data.

---

<!-- Slide 7 -->

Mechanism 05 · Cascaded Routing · Slide 07

## Cascaded Routing Balances Wait Time, Cost, and Quality Budgets

Why do teams ship smaller models or routers instead of the top leaderboard model?

### Exact Mechanism (`waiting_or_movement`)
- Routing easy requests to a fast cheap model and escalating only hard requests to a large model meets wait, cost, and quality limits together.

### Verified Result (`lab05_latency_cost_quality_serving_tradeoff.py`)
- **Budget (`1,000` queries, `75%` easy / `25%` hard):** `mean_latency <= 260 ms`, `cost <= $0.80 / 1k`, `accuracy >= 0.90`.
- **Small-only (`0%`):** `25.0 ms`, `$0.05 / 1k`, fails quality (`0.822`). **Giant-only (`100%`):** `0.971` accuracy, breaks wait (`925.0 ms`) and cost (`$2.55 / 1k`).
- **Feasible router window (`20%`–`25%` escalation):** `0.931`–`0.936` accuracy, `205`–`250 ms` mean wait, `$0.55`–`$0.675 / 1k`. At **30% escalation**, wait hits `295.0 ms` and breaks the budget.

---

<!-- Slide 8 -->

Mechanism 06 · Sliced Evaluation · Slide 08

## Sliced Evaluation Exposes Subgroup Failures Hidden by Global Averages

Why can a system score `96%` overall while failing almost half the time for one user group?

### Exact Mechanism (`sample_support`)
- Global averages are dominated by common easy cases, hiding both fairness harms and costly tail failures.
- Breaking metrics down by **meaningful user slices**—with enough test examples per slice—surfaces failures before launch.

### Verified Result (`lab06_sliced_evaluation_and_fairness.py`)
- **Majority `0.98` vs. minority `0.55` accuracy (`0.95` global gate):** At `5%` minority share, global accuracy is `0.9585` (passes gate while minority suffers `45%` error); failure becomes visible only at the **7% crossover** (`0.9499`).
- **Sample-support noise:** At `n = 5`, `95%` CI half-width is `±0.4361`; at `n = 200`, it tightens to `±0.0689`.

---

<!-- Slide 9 -->

What Every Production Check Proves

## How Every Production Check Catches Drift, Skew, and Silent Failure

| # | Mechanism | Limit | Verified Lab Result |
| --- | --- | --- | --- |
| 01 | **Shared Feature Code** | `information` | Skewed `0.196` → Shared `1.0` (`500` mismatches caught) |
| 02 | **Live Drift Telemetry** | `sample_support` | Offline `1.0` → Live `0.64` (`0.327` shift, alert triggered) |
| 03 | **Exploration Holdouts** | `feedback_or_delay` | Closed-loop `0` obs → `10%` holdout `57` obs (`0.789` rate) |
| 04 | **Deterministic Wrappers** | `boundary_constraint` | `97%` SQL model: `295` destructive → `0` guarded (`10,000` reqs) |
| 05 | **Cascaded Routing** | `waiting_or_movement` | `20%`–`25%` escalation passes SLA (`205`–`250 ms`); `30%` breaches |
| 06 | **Sliced Evaluation** | `sample_support` | `5%` slice (`0.55`) passes `0.9585` gate; `7%` crossover; `n=200` CI `±0.0689` |
