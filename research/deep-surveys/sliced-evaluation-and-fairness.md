# Deep Survey: Sliced Evaluation and Fairness

## Provenance & Inspection Scope
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `Testing, fairness, and responsible AI assurance`).
- **Prior Concept Packet:** `analysis/why-ladder/sliced-evaluation-and-fairness.json` (`id: course_concept:mlip-sliced-evaluation`, `fundamental_limit: sample_support`).
- **Verification Lab:** `labs/lab06_sliced_evaluation_and_fairness.py`.

## 1. Core Mechanism & Why-Ladder Analysis
How can a system score 96% overall accuracy while failing almost half the time for an entire group of users?

1. **What changed:** Sliced evaluation breaks accuracy, latency, and error rates down across meaningful subpopulations, edge cases, and rare high-cost slices instead of reporting one global average.
2. **Why it helps:** A 95% global score can mask 45% error on a 5% minority or high-stakes subgroup; slicing surfaces targeted failure pockets before release.
3. **Why that matters (`sample_support`):** Averages are dominated by the most common easy cases, hiding both fairness harms and costly tail outages.
4. **Simple picture:** A bridge inspector reporting that 98% of the bridge's bolts are intact while ignoring that all 2% of broken bolts are on the single main suspension cable.
5. **Disproof test:** If error rates are identical across every demographic, device, and edge-case slice, the global average matches every slice.

## 2. Deterministic Verification Evidence (`labs/lab06_sliced_evaluation_and_fairness.py`)
In `labs/lab06_sliced_evaluation_and_fairness.py` (majority slice `0.98` accuracy, minority slice `0.55` accuracy, global release gate `0.95`):
- **Subgroup share crossover:** At `5%` minority traffic, global accuracy is `0.9585`—passing the `0.95` global gate while the minority slice suffers `45%` error. The global average only drops below `0.95` once minority share reaches the **7% visibility crossover** (`0.9499`).
- **Sample-support noise sweep:** At `n = 5` test examples for a slice, the 95% confidence interval half-width is `±0.4361` (too noisy to gate); at `n = 200`, the half-width tightens to `±0.0689`.

## 3. Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Testing, fairness, and responsible AI assurance` (`raw-material/sources/cmu-mlip-s2026-home.html`).
- **Scope Boundary:** Sliced evaluation requires domain expertise to define meaningful slices and stratified test collection so rare slices have adequate sample support.
