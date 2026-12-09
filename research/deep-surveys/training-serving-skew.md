# Deep Survey: Training-Serving Skew

## Provenance & Inspection Scope
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `Automating and Testing ML Pipelines`, `Deploying a Model`, `Data Quality`).
- **Prior Concept Packet:** `analysis/why-ladder/training-serving-skew.json` (`id: course_concept:mlip-training-serving-skew`, `fundamental_limit: information`).

## 1. Core Mechanism & Why-Ladder Analysis
In production ML systems, teams frequently compute features in batch Python/SQL scripts during offline training and re-implement those transformations in low-latency Java/Go/C++ services during online inference.

1. **What changed:** Feature stores and shared transformation libraries execute the exact same versioned preprocessing code and point-in-time joins in both offline training and online serving.
2. **Why it helps:** Eliminating duplicate preprocessing implementations prevents subtle discrepancies (null defaults, timezone rounding, unit conversions) from feeding the live model inputs it never saw in training.
3. **Why that matters (`information`):** A statistical model has no syntax-error mechanism when an input feature silently shifts units or timezone; it simply outputs confident garbage without throwing an exception.
4. **Simple picture:** Training a pilot in a simulator whose altimeter reads feet while the real cockpit altimeter reads meters: the controls look identical, yet every decision is off by 3x.
5. **Disproof test:** Log raw serving inputs and replay them through the offline training pipeline: any mismatch between logged online features and replayed offline features exposes active skew.

## 2. Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Automating and Testing ML Pipelines`, `Deploying a Model`, `Data Quality`, and `M1: Modeling and First Deployment`.
- **Scope Boundary:** Eliminating code skew ensures identical feature computation for the same raw event, but real-world distribution drift still occurs over time even with zero code skew.

## 3. Deterministic Verification Link
- **Lab:** `labs/lab01_training_serving_skew.py` simulates a model trained on UTC-normalized features vs. a serving path with a timezone/unit mismatch, measuring accuracy collapse with zero HTTP/runtime exceptions and parity restoration when using a shared transform.
