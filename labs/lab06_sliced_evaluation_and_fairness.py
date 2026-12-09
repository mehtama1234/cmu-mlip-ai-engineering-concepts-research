#!/usr/bin/env python3
"""Zero-GPU Lab 06: Sliced Evaluation & Fairness (Global Average Masking Subgroup Failure)."""
from __future__ import annotations

import math


def simulate() -> dict:
    majority_acc = 0.98
    minority_acc = 0.55
    release_gate = 0.95

    # Sweep minority traffic share from 1% to 50%
    share_sweep = []
    visibility_crossover_share = None
    for share_pct in [1, 3, 5, 7, 10, 15, 25, 50]:
        share = share_pct / 100.0
        global_acc = round((1.0 - share) * majority_acc + share * minority_acc, 4)
        passes_global_gate = global_acc >= release_gate
        if not passes_global_gate and visibility_crossover_share is None:
            visibility_crossover_share = share
        share_sweep.append(
            {
                "minority_share": share,
                "global_accuracy": global_acc,
                "minority_slice_accuracy": minority_acc,
                "passes_95pct_global_gate": passes_global_gate,
            }
        )

    # Sweep slice sample size n to show estimation uncertainty (answer-changing condition)
    sample_sweep = []
    for n_slice in [5, 10, 25, 50, 100, 200]:
        se = math.sqrt(minority_acc * (1.0 - minority_acc) / n_slice)
        ci_half_width = round(1.96 * se, 4)
        sample_sweep.append(
            {
                "slice_sample_size": n_slice,
                "ci_95_half_width": ci_half_width,
                "reliable_below_10pct_margin": ci_half_width < 0.10,
            }
        )

    global_at_5pct = next(
        row["global_accuracy"] for row in share_sweep if row["minority_share"] == 0.05
    )
    ci_n5 = sample_sweep[0]["ci_95_half_width"]
    ci_n200 = sample_sweep[-1]["ci_95_half_width"]
    passed = (
        global_at_5pct >= release_gate
        and minority_acc < 0.60
        and visibility_crossover_share is not None
        and ci_n5 > 0.30
        and ci_n200 < 0.10
    )

    return {
        "lab_id": "lab06_sliced_evaluation_and_fairness",
        "topic": "Sliced Evaluation and Fairness",
        "fundamental_limit": "sample_support",
        "metrics": {
            "majority_slice_accuracy": majority_acc,
            "minority_slice_accuracy": minority_acc,
            "global_accuracy_at_5pct_minority": global_at_5pct,
            "global_gate_visibility_crossover_share": visibility_crossover_share,
            "ci_half_width_n5": ci_n5,
            "ci_half_width_n200": ci_n200,
            "share_sweep": share_sweep,
            "sample_size_sweep": sample_sweep,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
