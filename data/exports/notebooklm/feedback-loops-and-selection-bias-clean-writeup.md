# Why Retraining Only on Your Own Model's Past Decisions Creates Blind Echo Chambers — Clean Companion Writeup

> **Domain:** `cmu-mlip-ai-engineering-concepts-research` · **Fundamental Limit:** `feedback_or_delay` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** How can a recommendation or loan system accidentally blind itself by learning from its own past choices?

Whenever a system blocks an option, you never see what would have happened if it had been allowed. Retraining only on past choices creates a closed loop that hides entire groups of good options forever. Keeping a small random test slice open breaks the blind loop. If an outside grader checks every case regardless of what the system chose, no blind spot occurs.

## 2. 5-Rung Why-Ladder
1. **What changed:** Production data collection injects small controlled exploration slices (random holdouts) instead of logging outcomes exclusively on actions the current model chose.
2. **Why it helps:** You never observe whether a rejected loan would have repaid or an unshown item would have been clicked, so small exploration prevents self-reinforcing blind spots.
3. **Why that matters:** Closed-loop systems shape their own future training data; without exploration, early mistakes lock in permanently.
4. **Simple picture:** A restaurant manager who stops ordering fish because nobody ordered fish on a rainy Monday, then concludes months later that 'zero customers ever buy fish.'
5. **What would disprove it:** If you reserve a 2% randomized exploration slice, you immediately measure whether rejected categories actually perform well instead of staying blind to them.

## 3. Analogy & Where It Breaks
- **Familiar example:** Only ever inviting past attendees to a club meeting and concluding that nobody outside that small circle is interested.
- **Where it breaks:** In high-stakes domains like lending or medicine, random exploration carries real human cost and must be tightly bounded and ethically reviewed.

## 4. Active-Recall Transfer Check
- **Scenario:** A hiring screener auto-rejects candidates without a specific degree, and HR retrains the screener yearly using only hired employees' reviews.
- **Question:** *Why can the screener never discover strong non-degree talent, and how do you break the loop?*
- **Strong answer:** Identifies censored outcomes from a closed feedback loop and recommends bounded exploration or independent audit evaluations.
- **Common misconception:** Thinks retraining more frequently on fresh production logs automatically fixes selection bias.
