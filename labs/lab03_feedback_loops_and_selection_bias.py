"""Lab 03: Closed feedback loops vs controlled exploration holdout."""
from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(202603)
    rounds = 10
    batch_size = 200
    # Subgroup B is actually 85% positive, but initial model wrongly blocks Subgroup B
    true_pos_rate_b = 0.85

    # Closed loop: never explores B -> observes 0 positive samples from B
    closed_b_observed = 0
    closed_b_positive = 0
    for _ in range(rounds):
        for _ in range(batch_size):
            is_b = rng.random() < 0.3
            if not is_b:
                continue
            # Model blocks B, so outcome is censored
            continue

    # Exploration holdout (10% random exploration on blocked candidates)
    explore_b_observed = 0
    explore_b_positive = 0
    for _ in range(rounds):
        for _ in range(batch_size):
            is_b = rng.random() < 0.3
            if is_b and rng.random() < 0.10:
                explore_b_observed += 1
                if rng.random() < true_pos_rate_b:
                    explore_b_positive += 1

    estimated_b_rate = round(explore_b_positive / max(1, explore_b_observed), 3)
    passed = closed_b_observed == 0 and explore_b_observed > 20 and estimated_b_rate > 0.70
    return {
        "lab_id": "lab03_feedback_loops_and_selection_bias",
        "title": "Closed-Loop Censored Feedback vs Exploration Holdout",
        "passed": passed,
        "metrics": {
            "closed_loop_subgroup_b_observed": closed_b_observed,
            "exploration_subgroup_b_observed": explore_b_observed,
            "estimated_subgroup_b_positive_rate": estimated_b_rate,
        },
        "summary": "Without exploration, subgroup B remains completely censored (0 samples); a 10% holdout recovers true positive rate.",
    }


if __name__ == "__main__":
    print(simulate())
