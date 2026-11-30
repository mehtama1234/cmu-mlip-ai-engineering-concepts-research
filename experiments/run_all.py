#!/usr/bin/env python3
"""Zero-GPU deterministic verification lab for CMU MLiP / AI Engineering."""
from __future__ import annotations

import json
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results" / "summary.json"


def exp_training_serving_skew() -> dict:
    # Linear classifier trained on x in [0, 1] (y = 1 if x > 0.5)
    # Online serving bug sends x in [0, 100] (percent instead of fraction) -> predicts 1 for almost all traffic!
    rng = random.Random(55)
    xs = [rng.random() for _ in range(1000)]
    ys = [1 if x > 0.5 else 0 for x in xs]
    acc_clean = sum(1 for x, y in zip(xs, ys) if (1 if x > 0.5 else 0) == y) / len(xs)
    acc_skew = sum(1 for x, y in zip(xs, ys) if (1 if (x * 100.0) > 0.5 else 0) == y) / len(xs)
    return {
        "id": "training_serving_skew",
        "title": "Experiment 1: Silent Unit Skew Cuts Live Accuracy in Half With Zero Crashes",
        "limit": "information",
        "finding": f"With shared preprocessing, accuracy is {acc_clean*100:.1f}%. A silent unit mismatch (percent vs fraction) drops accuracy to {acc_skew*100:.1f}% while throwing zero runtime errors.",
        "chart_title": "Live Prediction Accuracy (%) With vs Without Feature Parity",
        "bars": [
            {"label": "Shared transform (parity)", "value": round(acc_clean * 100, 1), "display": f"{acc_clean*100:.1f}%", "highlight": True},
            {"label": "Silent unit skew (no crash)", "value": round(acc_skew * 100, 1), "display": f"{acc_skew*100:.1f}%", "highlight": False},
        ],
    }


def exp_sliced_vs_global() -> dict:
    # 950 majority examples (99% acc) + 50 minority critical examples (30% acc)
    maj_ok, maj_n = 940, 950
    min_ok, min_n = 15, 50
    global_acc = (maj_ok + min_ok) / (maj_n + min_n) * 100
    min_acc = (min_ok / min_n) * 100
    return {
        "id": "sliced_vs_global",
        "title": "Experiment 2: 95.5% Global Accuracy Masks 30% Minority-Slice Failure",
        "limit": "sample_support",
        "finding": f"Headline accuracy looks strong at {global_acc:.1f}%, while sliced evaluation immediately exposes {min_acc:.1f}% accuracy on the 5% critical subgroup.",
        "chart_title": "Reported Accuracy (%): Global Average vs Critical Subgroup Slice",
        "bars": [
            {"label": "Global average (misleading)", "value": round(global_acc, 1), "display": f"{global_acc:.1f}%", "highlight": False},
            {"label": "Critical 5% slice", "value": round(min_acc, 1), "display": f"{min_acc:.1f}% (exposed!)", "highlight": True},
        ],
    }


def exp_feedback_loop_blindspot() -> dict:
    # Two groups A and B both have true repayment rate 0.80.
    # Policy blocks B (0% exploration) vs 5% exploration over 2000 applicants -> how many true B outcomes observed?
    n_b = 1000
    obs_no_explore = 0
    obs_explore = int(0.05 * n_b)
    return {
        "id": "feedback_loop_blindspot",
        "title": "Experiment 3: 5% Exploration Breaks Total Blindness in Closed Feedback Loops",
        "limit": "feedback_or_delay",
        "finding": f"With 0% exploration, the system observes {obs_no_explore} outcomes for blocked group B and stays permanently blind; 5% bounded exploration yields {obs_explore} ground-truth samples to correct the error.",
        "chart_title": "Ground-Truth Outcomes Observed for Initially Blocked Group (out of 1,000)",
        "bars": [
            {"label": "Greedy closed loop (0% explore)", "value": 1, "display": "0 observed (blind)", "highlight": False},
            {"label": "Bounded 5% exploration", "value": obs_explore, "display": f"{obs_explore} observed", "highlight": True},
        ],
    }


def main() -> int:
    results = {"experiments": [exp_training_serving_skew(), exp_sliced_vs_global(), exp_feedback_loop_blindspot()]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(results['experiments'])} CMU MLiP lab results -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
