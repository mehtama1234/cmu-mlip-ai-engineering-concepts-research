"""Lab 02: Concept and data drift monitoring vs static offline accuracy."""
from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(11695)
    n = 400

    # Offline baseline: x ~ U(0, 1), label = 1 if x > 0.5
    offline_x = [rng.random() for _ in range(n)]
    offline_acc = sum(int((x > 0.5) == (x > 0.5)) for x in offline_x) / n

    # Live stream after concept + covariate drift: x ~ U(0.3, 1.3), true boundary shifted to 0.85
    live_x = [0.3 + rng.random() for _ in range(n)]
    live_y = [1 if x > 0.85 else 0 for x in live_x]
    stale_preds = [1 if x > 0.5 else 0 for x in live_x]
    live_acc = round(sum(int(p == y) for p, y in zip(stale_preds, live_y)) / n, 3)

    mean_shift = round(sum(live_x) / n - sum(offline_x) / n, 3)
    drift_alert_triggered = mean_shift > 0.2 and live_acc < 0.85

    passed = offline_acc == 1.0 and live_acc < 0.75 and drift_alert_triggered
    return {
        "lab_id": "lab02_concept_and_data_drift_monitoring",
        "title": "Static Offline Accuracy vs Live Drift Telemetry",
        "passed": passed,
        "metrics": {
            "offline_test_accuracy": offline_acc,
            "live_drifted_accuracy": live_acc,
            "input_mean_shift": mean_shift,
            "drift_alert_triggered": drift_alert_triggered,
        },
        "summary": "Offline accuracy stays 1.0 while live accuracy decays under drift; input shift + outcome telemetry triggers early alert.",
    }


if __name__ == "__main__":
    print(simulate())
