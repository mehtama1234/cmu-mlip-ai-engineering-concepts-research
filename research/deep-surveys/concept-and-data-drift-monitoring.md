# Deep Survey: Concept and Data Drift Monitoring

## Provenance & Inspection Scope
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `How to reliably deploy, monitor, and update models in production?`, `data quality`, `concept drift`, `Monitoring: Prometheus, Grafana`, `M3: Monitoring and CD`).
- **Prior Concept Packet:** `analysis/why-ladder/concept-and-data-drift-monitoring.json` (`id: course_concept:mlip-drift-monitoring`, `fundamental_limit: sample_support`).

## 1. Core Mechanism & Why-Ladder Analysis
Offline evaluation measures performance on a static historical snapshot. Once deployed, user populations, market conditions, and adversarial behavior evolve continuously.

1. **What changed:** Production monitoring tracks both input distribution shifts and delayed ground-truth telemetry (plus shadow/canary rollouts) instead of relying on pre-launch test accuracy.
2. **Why it helps:** Catching input shifts or rising proxy-vs-outcome gaps early triggers retraining or fallback rules before degraded predictions compound into business loss.
3. **Why that matters (`sample_support`):** Every offline test set is a frozen snapshot of the past; as inputs or conditional label rules evolve, past sample support stops covering live reality.
4. **Simple picture:** Navigating a river with last summer's depth chart after a spring flood moved every sandbar.
5. **Disproof test:** If input distributions stay stationary and the relationship between inputs and outcomes never changes, a one-time offline test set remains valid indefinitely.

## 2. Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Monitoring: Prometheus, Grafana`, `M3: Monitoring and CD`, and course questions on detecting `data quality` and `concept drift` in production.
- **Scope Boundary:** Input distribution drift alerts can fire on harmless shifts (e.g., benign seasonal volume changes) that do not degrade accuracy, so input telemetry must be paired with delayed ground-truth or proxy outcome checks.

## 3. Deterministic Verification Link
- **Lab:** `labs/lab02_concept_and_data_drift_monitoring.py` simulates stationary vs. drifting production streams (covariate shift and concept drift), showing static offline accuracy failing to warn while drift telemetry + delayed label checks detect degradation early.
