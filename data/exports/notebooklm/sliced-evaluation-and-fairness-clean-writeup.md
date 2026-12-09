# Why Overall Average Accuracy Hides Catastrophic Failures on Critical Subgroups — Clean Companion Writeup

> **Domain:** `cmu-mlip-ai-engineering-concepts-research` · **Fundamental Limit:** `sample_support` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** How can a system score 96% overall accuracy while failing almost half the time for an entire group of users?

An overall average is dominated by the largest, easiest group of cases. If a rare or high-stakes group makes up only five percent of traffic, heavy failure on that group barely dents the headline average. Checking each important slice separately reveals what the global average can hide. However, if a slice has only three test examples, its score stays noisy until you collect enough coverage.

## 2. 5-Rung Why-Ladder
1. **What changed:** Sliced evaluation breaks accuracy, latency, and error rates down across meaningful subpopulations, edge cases, and rare high-cost slices instead of reporting one global average.
2. **Why it helps:** A 95% global score can mask 45% error on a 5% minority or high-stakes subgroup; slicing surfaces targeted failure pockets before release.
3. **Why that matters:** Averages are dominated by the most common easy cases, hiding both fairness harms and costly tail outages.
4. **Simple picture:** A bridge inspector reporting that 98% of the bridge's bolts are intact while ignoring that all 2% of broken bolts are on the single main suspension cable.
5. **What would disprove it:** If error rates are identical across every demographic, device, and edge-case slice, the global average matches every slice.

## 3. Analogy & Where It Breaks
- **Familiar example:** A hospital boasting a 99% overall billing accuracy while silently overcharging 60% of pediatric emergency visits.
- **Where it breaks:** Pediatric visits are a clearly labeled department, whereas critical failure slices in AI products often require active error analysis to discover.

## 4. Active-Recall Transfer Check
- **Scenario:** A voice assistant has 96% word accuracy overall, but 35% of accented speakers abandon the app in week one.
- **Question:** *Why did the pre-launch global evaluation miss this failure, and what testing change prevents it?*
- **Strong answer:** Explains majority-weighted averaging hiding minority-slice failures and establishes stratified sliced test suites with minimum per-slice quality gates.
- **Common misconception:** Assumes optimizing global average loss automatically improves every subgroup.
