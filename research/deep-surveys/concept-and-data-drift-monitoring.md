# Live Input and Outcome Telemetry Catches Drift Missed by Static Tests

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `How to reliably deploy, monitor, and update models in production?`, `data quality`, `concept drift`, `Monitoring: Prometheus, Grafana`, `M3: Monitoring and CD`).
- **Prior Concept Packet:** `analysis/why-ladder/concept-and-data-drift-monitoring.json` (`id: course_concept:mlip-drift-monitoring`, `fundamental_limit: sample_support`).
- **Verification Lab:** `labs/lab02_concept_and_data_drift_monitoring.py`

## Why Do Models That Pass Every Pre-Launch Test Degrade After Launch?

Offline evaluation measures accuracy on a fixed historical snapshot. Once a model is live, user groups, market conditions, and outside behavior change continuously, so past test examples stop matching live inputs and outcomes.

1. **What changed:** Live monitoring tracks both incoming feature shifts and delayed ground-truth outcomes (alongside shadow and canary rollouts) instead of trusting pre-launch test scores alone.
2. **Why it helps:** Spotting input shifts or widening gaps between predicted scores and real outcomes early triggers retraining or safe fallbacks before bad predictions compound into business losses.
3. **Why that matters (`sample_support`):** Every offline test set is a frozen snapshot of the past; as inputs or real-world label rules change, past sample coverage stops representing live reality.
4. **Concrete picture:** Steering a boat down a river using last summer's depth chart after a spring flood moved every sandbar.
5. **Disproof test:** If input distributions stay fixed and the rule linking inputs to outcomes never changes, a one-time offline test set stays valid indefinitely.

## Deterministic Verification Evidence (`labs/lab02_concept_and_data_drift_monitoring.py`)
- In `labs/lab02_concept_and_data_drift_monitoring.py`, static offline test accuracy remains `1.0` (`100.0%`), giving zero warning before launch.
- Under live drift, accuracy falls to `0.64` (`64.0%`) as input mean shifts by `0.327`, and combining input-shift tracking with delayed outcome checks triggers an early drift alert (`drift_alert_triggered: true`).

## Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Monitoring: Prometheus, Grafana`, `M3: Monitoring and CD`, and course topics on detecting `data quality` and `concept drift` in production.
- **Scope Boundary:** Input-shift alerts can fire on harmless changes (such as normal seasonal volume swings) that do not hurt accuracy, so input checks must be paired with delayed ground-truth or outcome checks.
