# Sliced Evaluation Exposes Subgroup Failures Hidden by Global Averages

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `Testing, fairness, and responsible AI assurance`).
- **Prior Concept Packet:** `analysis/why-ladder/sliced-evaluation-and-fairness.json` (`id: course_concept:mlip-sliced-evaluation`, `fundamental_limit: sample_support`).
- **Verification Lab:** `labs/lab06_sliced_evaluation_and_fairness.py`

## Why Can a System Score 96% Overall While Failing Almost Half the Time for One User Group?

Global averages weight every example equally, so common easy cases drown out severe errors on smaller subgroups or rare high-stakes cases.

1. **What changed:** Sliced evaluation reports accuracy, waiting time, and error rates separately across meaningful user groups, edge cases, and high-cost slices instead of relying on one overall average.
2. **Why it helps:** A `95%` global score can hide a `45%` error rate on a `5%` minority subgroup; slicing surfaces targeted failure pockets before release.
3. **Why that matters (`sample_support`):** Overall averages are dominated by majority cases, masking both fairness harms and costly tail failures, while tiny slices need enough test examples to measure reliably.
4. **Concrete picture:** A bridge inspector reporting that `98%` of bolts are intact while ignoring that all `2%` of broken bolts sit on the single main suspension cable.
5. **Disproof test:** If error rates are identical across every user group, device, and edge-case slice, the global average matches every slice.

## Deterministic Verification Evidence (`labs/lab06_sliced_evaluation_and_fairness.py`)
In `labs/lab06_sliced_evaluation_and_fairness.py` (majority slice `0.98` accuracy, minority slice `0.55` accuracy, global release gate `0.95`):
- **Subgroup share crossover:** At `5%` minority share, global accuracy is `0.9585`—passing the `0.95` global gate while the minority slice suffers `45%` error. The global average only drops below `0.95` once minority share reaches the **7% visibility crossover** (`0.9499`).
- **Sample-support noise sweep:** At `n = 5` test examples for a slice, the `95%` confidence interval half-width is `±0.4361` (too noisy to gate); at `n = 200`, the half-width tightens to `±0.0689`.

## Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Testing, fairness, and responsible AI assurance` (`raw-material/sources/cmu-mlip-s2026-home.html`).
- **Scope Boundary:** Sliced evaluation requires domain knowledge to define meaningful slices and stratified test collection so rare slices have enough sample support.
