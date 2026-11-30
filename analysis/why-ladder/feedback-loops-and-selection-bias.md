# Why Retraining Only on Your Own Model's Past Decisions Creates Blind Echo Chambers

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mlip-feedback-loops`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cmu-mlip-s2026-home.html`
- **SHA-256:** `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Production data collection injects small controlled exploration slices (random holdouts) instead of logging outcomes exclusively on actions the current model chose.
2. **Why it helps:** You never observe whether a rejected loan would have repaid or an unshown item would have been clicked, so small exploration prevents self-reinforcing blind spots.
3. **Why that matters (`feedback_or_delay` limit):** Closed-loop systems shape their own future training data; without exploration, early mistakes lock in permanently.
4. **Simple picture:** A restaurant manager who stops ordering fish because nobody ordered fish on a rainy Monday, then concludes months later that 'zero customers ever buy fish.'
5. **Disproof test:** If you reserve a 2% randomized exploration slice, you immediately measure whether rejected categories actually perform well instead of staying blind to them.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `choice`, `hide`, `loop`, `test`, `blind`
- **Question & purpose:** How can a recommendation or loan system accidentally blind itself by learning from its own past choices?
- **Plain answer:** Whenever a system blocks an option, you never see what would have happened if it had been allowed. Retraining only on past choices creates a closed loop that hides entire groups of good options forever. Keeping a small random test slice open breaks the blind loop.
- **Answer-changing condition:** If every decision is independently graded by an external oracle regardless of what the system chose, no self-selection blind spot occurs.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Only ever inviting past attendees to a club meeting and concluding that nobody outside that small circle is interested.
- **What the analogy does NOT preserve:** In high-stakes domains like lending or medicine, random exploration carries real human cost and must be tightly bounded and ethically reviewed.
- **Unfamiliar transfer puzzle:** A hiring screener auto-rejects candidates without a specific degree, and HR retrains the screener yearly using only hired employees' reviews. Why can the screener never discover strong non-degree talent?
- **Same mechanism:** Censored feedback hides outcomes for rejected actions; without controlled exploration or external evaluation, the loop self-reinforces.

### Transfer Rubric

- **Strong:** Identifies censored outcomes from a closed feedback loop and recommends bounded exploration or independent audit evaluations.
- **Partial:** Notes the dataset lacks non-degree hires without explaining the closed-loop retraining mechanism.
- **Misconception:** Thinks retraining more frequently on fresh production logs automatically fixes selection bias.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Censored feedback loop** | A closed loop where outcomes are observed only for actions the deployed model selected. |
| **Controlled exploration holdout** | A small randomized traffic slice used to keep unbiased visibility into unselected options. |

### Evidence Boundaries

- **Boundaries:** Covers closed-loop production bias from CMU MLiP Spring 2026.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/cmu-mlip-s2026-home.html: Feedback loops, experimentation, and continuous updates
