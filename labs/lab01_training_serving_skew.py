"""Lab 01: Training-serving skew from duplicated preprocessing vs shared transform."""
from __future__ import annotations

import random


def _offline_transform(hour_utc: int, amount_usd: float) -> tuple[int, float]:
    return (1 if 0 <= hour_utc <= 5 else 0), amount_usd / 100.0


def _skewed_online_transform(hour_utc: int, amount_usd: float) -> tuple[int, float]:
    # Buggy online path: shifts UTC by -5h (local time) and forgets /100 scaling
    local_hour = (hour_utc - 5) % 24
    return (1 if 0 <= local_hour <= 5 else 0), amount_usd


def _predict_fraud(is_night: int, scaled_amt: float) -> int:
    score = 1.5 * is_night + 0.8 * scaled_amt
    return 1 if score >= 2.2 else 0


def simulate() -> dict:
    rng = random.Random(17645)
    n = 500
    events = [(rng.randint(0, 23), round(rng.uniform(10.0, 250.0), 2)) for _ in range(n)]

    truth = [_predict_fraud(*_offline_transform(h, a)) for h, a in events]
    skewed_preds = [_predict_fraud(*_skewed_online_transform(h, a)) for h, a in events]
    shared_preds = [_predict_fraud(*_offline_transform(h, a)) for h, a in events]

    skewed_acc = round(sum(int(a == b) for a, b in zip(truth, skewed_preds)) / n, 3)
    shared_acc = round(sum(int(a == b) for a, b in zip(truth, shared_preds)) / n, 3)
    parity_mismatches = sum(
        int(_offline_transform(h, a) != _skewed_online_transform(h, a)) for h, a in events
    )

    passed = shared_acc == 1.0 and skewed_acc < 0.7 and parity_mismatches > 0
    return {
        "lab_id": "lab01_training_serving_skew",
        "title": "Training-Serving Skew vs Shared Transform Parity",
        "passed": passed,
        "metrics": {
            "events": n,
            "skewed_online_accuracy": skewed_acc,
            "shared_transform_accuracy": shared_acc,
            "parity_mismatches_caught": parity_mismatches,
        },
        "summary": "Duplicated online preprocessing drops accuracy with zero runtime exceptions; shared transform restores 1.0 parity.",
    }


if __name__ == "__main__":
    print(simulate())
