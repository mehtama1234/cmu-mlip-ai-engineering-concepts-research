# cmu-mlip-ai-engineering-concepts-research — Why Retraining Only on Your Own Model's Past Decisions Creates Blind Echo Chambers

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

---

# Why Retraining Only on Your Own Model's Past Decisions Creates Blind Echo Chambers

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** choice, hide, loop, test, blind

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a recommendation or loan system accidentally blind itself by learning from its own past choices?

Whenever a system blocks an option, you never see what would have happened if it had been allowed. Retraining only on past choices creates a closed loop that hides entire groups of good options forever. Keeping a small random test slice open breaks the blind loop. If an outside grader checks every case regardless of what the system chose, no blind spot occurs.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Production data collection injects small controlled exploration slices (random holdouts) instead of logging outcomes exclusively on actions the current model chose.
2. **Why it helps:** You never observe whether a rejected loan would have repaid or an unshown item would have been clicked, so small exploration prevents self-reinforcing blind spots.
3. **Why that matters:** Closed-loop systems shape their own future training data; without exploration, early mistakes lock in permanently.
4. **Simple picture:** A restaurant manager who stops ordering fish because nobody ordered fish on a rainy Monday, then concludes months later that 'zero customers ever buy fish.'
5. **What would disprove it:** If you reserve a 2% randomized exploration slice, you immediately measure whether rejected categories actually perform well instead of staying blind to them.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Only ever inviting past attendees to a club meeting and concluding that nobody outside that small circle is interested.
- **Where the analogy breaks:** In high-stakes domains like lending or medicine, random exploration carries real human cost and must be tightly bounded and ethically reviewed.
- **Boundary / counterexample:** In high-stakes domains (lending, healthcare), random exploration carries human cost and must be tightly bounded or replaced with external audits.
- **Transfer puzzle:** A hiring screener auto-rejects candidates without a specific degree, and HR retrains the screener yearly using only hired employees' reviews. *Why can the screener never discover strong non-degree talent, and how do you break the loop?*
  - *Strong answer:* Identifies censored outcomes from a closed feedback loop and recommends bounded exploration or independent audit evaluations.
  - *Common misconception:* Thinks retraining more frequently on fresh production logs automatically fixes selection bias.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Censored feedback loop** (a closed loop where outcomes are observed only for actions the deployed model selected), **Controlled exploration holdout** (a small randomized traffic slice keeping unbiased visibility into unselected options)
- **Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a69…`)
- **What proof does not establish:** Exploration alone does not fix label noise or delayed outcomes if feedback arrives months later.
