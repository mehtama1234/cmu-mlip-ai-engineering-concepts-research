#!/usr/bin/env python3
"""Zero-GPU Lab 05: Latency, Cost, and Quality Serving Tradeoffs (Cascaded Routing)."""
from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(42)
    n_queries = 1000
    p_easy = 0.75

    small_lat_ms, small_cost_1k = 25.0, 0.05
    giant_lat_ms, giant_cost_1k = 900.0, 2.50
    sla_mean_ms = 260.0
    sla_cost_1k = 0.80
    min_quality = 0.90

    # Generate deterministic query stream: (is_easy, router_difficulty_score)
    queries = []
    for _ in range(n_queries):
        is_easy = rng.random() < p_easy
        # Easy queries have low difficulty score ~0.25, hard ~0.80 (with overlap)
        diff = rng.gauss(0.25 if is_easy else 0.80, 0.12)
        queries.append((is_easy, diff))

    # Sweep escalation rate (fraction of hardest queries sent to giant model)
    sorted_by_diff = sorted(queries, key=lambda x: x[1], reverse=True)
    sweep = []
    sla_breach_crossover = None
    quality_pass_crossover = None

    for esc_pct in [0, 10, 20, 25, 30, 40, 60, 80, 100]:
        esc_frac = esc_pct / 100.0
        n_esc = int(n_queries * esc_frac)
        latencies = []
        total_cost = 0.0
        correct = 0
        for idx, (is_easy, _) in enumerate(sorted_by_diff):
            escalated = idx < n_esc
            if escalated:
                lat = small_lat_ms + giant_lat_ms
                cost = (small_cost_1k + giant_cost_1k) / 1000.0
                acc_prob = 0.98 if is_easy else 0.92
            else:
                lat = small_lat_ms
                cost = small_cost_1k / 1000.0
                acc_prob = 0.94 if is_easy else 0.52
            latencies.append(lat)
            total_cost += cost
            if rng.random() < acc_prob:
                correct += 1

        latencies.sort()
        p99_ms = latencies[int(0.99 * n_queries) - 1]
        mean_ms = round(sum(latencies) / n_queries, 2)
        cost_1k = round(total_cost, 4)
        acc = round(correct / n_queries, 4)
        sla_ok = mean_ms <= sla_mean_ms and cost_1k <= sla_cost_1k
        all_ok = sla_ok and acc >= min_quality

        if acc >= min_quality and quality_pass_crossover is None:
            quality_pass_crossover = esc_frac
        if not sla_ok and sla_breach_crossover is None:
            sla_breach_crossover = esc_frac

        sweep.append(
            {
                "escalation_rate": esc_frac,
                "accuracy": acc,
                "mean_latency_ms": mean_ms,
                "p99_latency_ms": p99_ms,
                "cost_per_1k": cost_1k,
                "meets_sla_and_quality": all_ok,
            }
        )

    small_only = sweep[0]
    giant_only = sweep[-1]
    feasible_points = [row for row in sweep if row["meets_sla_and_quality"]]
    passed = (
        small_only["accuracy"] < min_quality
        and not giant_only["meets_sla_and_quality"]
        and sla_breach_crossover is not None
        and len(feasible_points) > 0
    )

    return {
        "lab_id": "lab05_latency_cost_quality_serving_tradeoff",
        "topic": "Latency, Cost, and Quality Serving Tradeoff",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "small_only_accuracy": small_only["accuracy"],
            "giant_only_p99_ms": giant_only["p99_latency_ms"],
            "giant_only_cost_per_1k": giant_only["cost_per_1k"],
            "quality_pass_min_escalation": quality_pass_crossover,
            "sla_breach_crossover_escalation": sla_breach_crossover,
            "feasible_router_points": len(feasible_points),
            "sweep": sweep,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
