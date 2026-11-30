# Why Overall Average Accuracy Hides Catastrophic Failures on Critical Subgroups

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mlip-sliced-evaluation`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cmu-mlip-s2026-home.html`
- **SHA-256:** `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Sliced evaluation breaks accuracy, latency, and error rates down across meaningful subpopulations, edge cases, and rare high-cost slices instead of reporting one global average.
2. **Why it helps:** A 95% global score can mask 40% error on a 5% minority or high-stakes subgroup; slicing surfaces targeted failure pockets before release.
3. **Why that matters (`sample_support` limit):** Averages are dominated by the most common easy cases, hiding both fairness harms and costly tail outages.
4. **Simple picture:** A bridge inspector reporting that 98% of the bridge's bolts are intact while ignoring that all 2% of broken bolts are on the single main suspension cable.
5. **Disproof test:** If error rates are identical across every demographic, device, and edge-case slice, the global average matches every slice.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `group`, `average`, `hide`, `slice`, `rare`
- **Question & purpose:** How can a system score 96% overall accuracy while failing almost half the time for an entire group of users?
- **Plain answer:** An overall average is dominated by the largest, easiest group of cases. If a rare or high-stakes group makes up only five percent of traffic, total failure on that group barely dents the headline average. Checking each important slice separately reveals what the global average hides.
- **Answer-changing condition:** If a slice has only three test examples, its sliced score is noisy until you collect targeted test coverage for that slice.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A hospital boasting a 99% overall billing accuracy while silently overcharging 60% of pediatric emergency visits.
- **What the analogy does NOT preserve:** Pediatric visits are a clearly labeled department, whereas critical failure slices in AI products often require active error analysis to discover.
- **Unfamiliar transfer puzzle:** A voice assistant has 96% word accuracy overall, but 35% of accented speakers abandon the app in week one. Why did the pre-launch global eval miss this?
- **Same mechanism:** Majority-group volume masked poor minority-slice accuracy in the global average.

### Transfer Rubric

- **Strong:** Explains majority-weighted averaging hiding minority-slice failures and establishes stratified sliced test suites with minimum per-slice quality gates.
- **Partial:** Says the test set needed more accented audio without naming sliced reporting and per-slice release gates.
- **Misconception:** Assumes optimizing global average loss automatically improves every subgroup.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Sliced evaluation** | Measuring model quality separately on critical subpopulations and edge cases rather than one aggregate average. |
| **Stratified test suite** | A test set deliberately populated with enough examples per rare slice to measure error reliably. |

### Evidence Boundaries

- **Boundaries:** Covers sliced assurance from CMU MLiP Spring 2026; defining relevant slices requires domain expertise.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/cmu-mlip-s2026-home.html: Testing, fairness, and responsible AI assurance
