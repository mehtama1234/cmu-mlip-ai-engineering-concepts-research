# High Offline Accuracy Fails in Live Service Without System Guards

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`)
- **Evidence Base:** `research/deep-surveys/*.md` (6 surveys) and `data/exports/lab-verification-results.json` (`6/6` verified labs)

## Why Do Models That Score Near 100% in Offline Tests Break Quietly After Launch?

A **trained model** is a statistical function that turns input numbers into guesses based on patterns seen in past data. **Production machine learning engineering** is the surrounding software that prepares inputs, serves guesses under tight time and cost budgets, checks outputs for safety, watches for changing data, and collects honest feedback for the next update. A model that scores `100%` on a static test file can still drop to `19.6%` accuracy on day one if live code computes inputs differently, miss `45%` errors on a `5%` user slice hidden inside a `95.85%` global score, or cause `295` destructive database writes per `10,000` requests at `97%` accuracy. Every design choice in CMU MLiP Spring 2026 answers one of four physical or data limits: **missing or mismatched input meaning** (`information`), **frozen past samples no longer covering live users** (`sample_support`), **closed-loop choices hiding their own mistakes** (`feedback_or_delay`), **human waiting-time and cost ceilings** (`waiting_or_movement`), and **probabilistic error rates that never reach zero** (`boundary_constraint`).

## Four Production Realities That Govern Every Live System

Every mechanism in this paper traces back to four engineering constraints:
- **Models Never Raise Input-Meaning Errors:** If live code shifts a unit or timezone, the model still runs without crashing and outputs confident wrong answers.
- **Static Test Sets Freeze the Past:** Historical test files cannot warn when live users, prices, or rules shift after launch, nor can one global average reveal failures inside small user groups.
- **Live Decisions Shape Future Training Data:** When a model blocks an applicant or hides an item, the system never observes what would have happened, locking in early mistakes.
- **Probabilistic Models Always Have a Non-Zero Error Rate:** Even `97%` or `99%` accuracy leaves hundreds of failures per `10,000` requests, requiring hard code boundaries and fast/cheap routing to meet service budgets.

## 1. Shared Feature Code Stops Silent Accuracy Collapse (19.6% → 100.0%) `information`

In many teams, data scientists compute features in batch Python or SQL scripts during offline training, while backend engineers rewrite those same steps in fast Java, Go, or C++ services for live serving. When those two code paths drift on missing-value defaults, timezone rounding, or unit conversions, the live model receives inputs it never saw during training.

In `labs/lab01_training_serving_skew.py` (`500` simulated events), a duplicated live preprocessing path with a timezone/unit mismatch drops live accuracy from `1.0` (`100.0%`) down to `0.196` (`19.6%`) while throwing **zero** runtime or HTTP exceptions. Using a shared, versioned feature transformation and point-in-time joins across offline training and live serving catches all `500` parity mismatches and restores `1.0` (`100.0%`) accuracy.

**Disproof Test:** Log raw live inputs and replay them through the offline training pipeline; any difference between logged live features and replayed offline features exposes active code skew.

## 2. Live Input and Outcome Telemetry Catches Drift Missed by Static Tests `sample_support`

Pre-launch testing measures accuracy on a fixed historical snapshot. Once the model serves live users, populations, habits, and outside rules shift continuously, leaving past test coverage behind.

In `labs/lab02_concept_and_data_drift_monitoring.py`, static offline test accuracy stays at `1.0` (`100.0%`), giving zero pre-launch warning. Under live data and rule drift, accuracy drops to `0.64` (`64.0%`) while the input mean shifts by `0.327`. Tracking incoming feature shifts alongside delayed ground-truth outcomes triggers an early drift alert (`drift_alert_triggered: true`) before bad predictions compound.

**Scope & Disproof Test:** Input-shift alerts alone can fire on harmless seasonal swings, so input checks must be paired with delayed outcome checks. If input distributions and input-to-outcome rules never change, a one-time offline test remains valid indefinitely.

## 3. Small Random Holdouts Break Closed-Loop Selection Blind Spots `feedback_or_delay`

When a model acts as a gatekeeper—approving loans, ranking items, or screening applicants—the system records outcomes only for the options the model allowed. Retraining solely on those logged outcomes hides every rejected group, turning an early mistake into a permanent blind spot.

In `labs/lab03_feedback_loops_and_selection_bias.py`, a closed-loop system without exploration observes `0` samples from a wrongly blocked subgroup B (`closed_loop_subgroup_b_observed: 0`), so the model never learns that subgroup B is profitable. Adding a `10%` randomized exploration holdout observes `57` subgroup B samples and recovers an estimated positive rate of `0.789` (`78.9%`).

**Scope & Disproof Test:** In high-stakes settings (lending, hiring, healthcare), randomized exploration carries real human cost and must be tightly bounded, consented, or replaced by external audits. Reserving a small randomized slice immediately tests whether rejected groups actually perform well.

## 4. Deterministic Wrappers Contain Inevitable Model Mistakes (295 → 0 Destructive Writes) `boundary_constraint`

Statistical and language models are probabilistic. Raising accuracy from `97%` to `99%` still leaves `10,000` errors per million requests, so safety cannot wait for a `100%` accurate model.

In `labs/lab04_system_level_guardrails_around_unreliable_models.py` (`10,000` simulated requests to a `97%`-accurate SQL-generating model), an unguarded path executes `295` destructive queries (`unguarded_destructive_execs: 295`). Wrapping the model with a deterministic read-only allowlist and safe fallbacks blocks `100%` of destructive writes (`guarded_destructive_execs: 0`) and triggers `295` safe fallbacks.

**Disproof Test:** Injecting a deliberately harmful model output into the wrapped system must trigger a safe fallback or human review rather than corrupting live data.

## 5. Cascaded Routing Balances Wait Time, Cost, and Quality Budgets `waiting_or_movement`

Why do production teams often ship a smaller model or a router instead of the highest-scoring leaderboard model? Because a model that is `1%` more accurate offline but `10x` slower or `20x` costlier breaks interactive user loops and unit economics.

In `labs/lab05_latency_cost_quality_serving_tradeoff.py` (`1,000` queries, `75%` easy / `25%` hard, budget `mean_latency <= 260 ms`, `cost <= $0.80 / 1k`, `accuracy >= 0.90`):
- **Small-only (`0%` escalation):** Hits `25.0 ms` mean wait and `$0.05 / 1k`, but fails quality at `0.822` accuracy.
- **Giant-only (`100%` escalation):** Reaches `0.971` accuracy, but breaks both wait and cost budgets (`925.0 ms` mean/p99 wait, `$2.55 / 1k`).
- **Cascaded router (`20%`–`25%` escalation):** Meets all three limits (`0.931`–`0.936` accuracy, `205`–`250 ms` mean wait, `$0.55`–`$0.675 / 1k`). At the **30% escalation crossover**, mean wait hits `295.0 ms` and breaks the wait budget.

**Disproof Test:** In an offline overnight batch job with no interactive wait limit and low volume, running the slow high-accuracy model on every item can be rational.

## 6. Sliced Evaluation Exposes Subgroup Failures Hidden by Global Averages `sample_support`

A single global average weights every request equally, allowing common easy cases to mask severe failures on smaller user groups or rare high-stakes cases.

In `labs/lab06_sliced_evaluation_and_fairness.py` (majority slice `0.98` accuracy, minority slice `0.55` accuracy, global release gate `0.95`):
- **Subgroup share crossover:** At `5%` minority share, global accuracy is `0.9585`—passing the `0.95` global gate while the minority group suffers `45%` error. The global score only drops below `0.95` at the **7% visibility crossover** (`0.9499`).
- **Sample-support noise:** With `n = 5` test examples in a slice, the `95%` confidence interval half-width is `±0.4361` (too noisy to gate); at `n = 200`, the half-width tightens to `±0.0689`.

**Disproof Test:** If error rates are identical across every user group, device, and edge-case slice, the global average matches every slice.

## Reproducible Verification Ledger Across All 6 Production Mechanisms

| # | Pillar (Plain Name) | Fundamental Limit | Key Verified Lab Result |
| --- | --- | --- | --- |
| 01 | **Shared Feature Code** (`lab01`) | `information` | Skewed live path `0.196` vs. shared code `1.0` (`500` mismatches caught, `0` exceptions) |
| 02 | **Live Drift Telemetry** (`lab02`) | `sample_support` | Offline `1.0` vs. live drifted `0.64` (`0.327` input mean shift; alert triggered) |
| 03 | **Exploration Holdouts** (`lab03`) | `feedback_or_delay` | Closed-loop `0` subgroup B observed vs. `10%` holdout `57` observed (`0.789` rate) |
| 04 | **Deterministic Wrappers** (`lab04`) | `boundary_constraint` | `97%` SQL model: `295` destructive runs unguarded → `0` guarded (`10,000` requests) |
| 05 | **Cascaded Serving Router** (`lab05`) | `waiting_or_movement` | `20%`–`25%` escalation meets SLA (`0.931`–`0.936` acc, `205`–`250 ms`); `30%` breaches (`295 ms`) |
| 06 | **Sliced Evaluation** (`lab06`) | `sample_support` | `5%` minority (`0.55` acc) passes `0.9585` global gate; `7%` crossover (`0.9499`); `n=200` CI `±0.0689` |
