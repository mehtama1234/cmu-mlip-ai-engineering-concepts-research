# Small Random Holdouts Break Closed-Loop Selection Blind Spots

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `feedback loops`, `Testing and Experimenting in Production`, `M4: Fairness, Security and Feedback Loops`).
- **Prior Concept Packet:** `analysis/why-ladder/feedback-loops-and-selection-bias.json` (`id: course_concept:mlip-feedback-loops`, `fundamental_limit: feedback_or_delay`).
- **Verification Lab:** `labs/lab03_feedback_loops_and_selection_bias.py`

## Why Does Retraining on Live Outcomes Lock In Early Model Mistakes?

When a live model acts as a gatekeeper—approving loans, ranking items, or screening applicants—outcomes are recorded only for the choices the model allowed. Retraining solely on those logged outcomes hides every group the model rejected, creating a self-reinforcing blind spot.

1. **What changed:** Live data collection sets aside small random exploration slices (holdouts) instead of logging outcomes only on actions the current model approved.
2. **Why it helps:** You never learn whether a rejected loan would have repaid or an unshown item would have been clicked unless a small random slice tests those rejected options.
3. **Why that matters (`feedback_or_delay`):** Closed-loop systems shape their own future training data; without exploration, early filtering mistakes lock in permanently.
4. **Concrete picture:** A restaurant owner stops buying fish because nobody ordered fish on one rainy Monday, then concludes months later that zero customers ever want fish.
5. **Disproof test:** Reserving a small randomized exploration slice immediately reveals whether rejected groups actually perform well instead of leaving the model blind to them.

## Deterministic Verification Evidence (`labs/lab03_feedback_loops_and_selection_bias.py`)
- In `labs/lab03_feedback_loops_and_selection_bias.py`, a closed-loop system without exploration observes `0` samples from subgroup B (`closed_loop_subgroup_b_observed: 0`), permanently locking out a profitable group.
- Adding a `10%` exploration holdout observes `57` subgroup B samples and recovers an estimated positive rate of `0.789` (`78.9%`).

## Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Testing and Experimenting in Production` (A/B testing, canary releases) and `M4: Fairness, Security and Feedback Loops`.
- **Scope Boundary:** In high-stakes settings (lending, hiring, healthcare), randomized exploration carries real human cost and must be tightly bounded, consented, or replaced by external audit evaluations.
