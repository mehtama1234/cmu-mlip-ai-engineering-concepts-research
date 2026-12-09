# Deep Survey: Feedback Loops & Selection Bias

## Provenance & Inspection Scope
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `feedback loops`, `Testing and Experimenting in Production`, `M4: Fairness, Security and Feedback Loops`).
- **Prior Concept Packet:** `analysis/why-ladder/feedback-loops-and-selection-bias.json` (`id: course_concept:mlip-feedback-loops`, `fundamental_limit: feedback_or_delay`).

## 1. Core Mechanism & Why-Ladder Analysis
When a production model acts as a gatekeeper (approving loans, ranking items, screening applicants), outcomes are observed only for the actions the model allowed. Retraining exclusively on those logged outcomes creates a self-reinforcing blind spot.

1. **What changed:** Production data collection injects small controlled exploration slices (random holdouts) instead of logging outcomes exclusively on actions the current model chose.
2. **Why it helps:** You never observe whether a rejected loan would have repaid or an unshown item would have been clicked, so small exploration prevents self-reinforcing blind spots.
3. **Why that matters (`feedback_or_delay`):** Closed-loop systems shape their own future training data; without exploration, early mistakes lock in permanently.
4. **Simple picture:** A restaurant manager who stops ordering fish because nobody ordered fish on a rainy Monday, then concludes months later that "zero customers ever buy fish."
5. **Disproof test:** If you reserve a 2% randomized exploration slice, you immediately measure whether rejected categories actually perform well instead of staying blind to them.

## 2. Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Testing and Experimenting in Production` (A/B testing, canary releases) and `M4: Fairness, Security and Feedback Loops`.
- **Scope Boundary:** In high-stakes domains (lending, hiring, healthcare), randomized exploration carries real human cost and must be tightly bounded, consented, or replaced by external audit evaluations.

## 3. Deterministic Verification Link
- **Lab:** `labs/lab03_feedback_loops_and_selection_bias.py` simulates multi-round retraining with vs. without a 5% exploration holdout when an initial model wrongly blocks a profitable subgroup, showing closed-loop lock-in vs. recovery under exploration.
