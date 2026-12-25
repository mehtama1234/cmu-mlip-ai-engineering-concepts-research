# Shared Feature Code Prevents Silent Live Accuracy Collapse

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `Automating and Testing ML Pipelines`, `Deploying a Model`, `Data Quality`).
- **Prior Concept Packet:** `analysis/why-ladder/training-serving-skew.json` (`id: course_concept:mlip-training-serving-skew`, `fundamental_limit: information`).
- **Verification Lab:** `labs/lab01_training_serving_skew.py`

## Why Does a Model Fail Quietly in Production When Its Offline Test Score Was 100%?

In production machine learning systems, teams often compute input features in batch Python or SQL scripts during offline training and rewrite those same steps in fast Java, Go, or C++ services during live serving. Even small differences in missing-value defaults, timezone rounding, or unit conversions feed the live model numbers it never saw during training, causing silent accuracy collapse with zero software errors.

1. **What changed:** Feature stores and shared transformation libraries run the exact same versioned preprocessing code and point-in-time joins in both offline training and live serving.
2. **Why it helps:** Removing duplicate preprocessing code stops subtle mismatches in defaults, rounding, or units from reaching the live model.
3. **Why that matters (`information`):** A statistical model has no built-in check when an input silently switches units or timezone; it outputs confident wrong answers without raising an exception.
4. **Concrete picture:** A pilot trains in a simulator whose altitude gauge reads in feet, then flies a real plane whose gauge reads in meters: every dial looks normal, yet every reading is off by 3x.
5. **Disproof test:** Log raw live inputs and replay them through the offline training pipeline; any difference between logged live features and replayed offline features exposes active code skew.

## Deterministic Verification Evidence (`labs/lab01_training_serving_skew.py`)
- Across `500` simulated events (`labs/lab01_training_serving_skew.py`), a duplicated live preprocessing path with a silent unit/timezone mismatch drops accuracy to `0.196` (`19.6%`) with zero runtime exceptions.
- Switching to a shared transformation catches all `500` parity mismatches and restores live accuracy to `1.0` (`100.0%`).

## Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Automating and Testing ML Pipelines`, `Deploying a Model`, `Data Quality`, and `M1: Modeling and First Deployment`.
- **Scope Boundary:** Removing code skew guarantees identical feature values for the same raw event, but real-world data still shifts over time even with zero code skew.
