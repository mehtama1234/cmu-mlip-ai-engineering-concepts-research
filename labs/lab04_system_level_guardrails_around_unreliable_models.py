"""Lab 04: Deterministic guardrails around a 97%-accurate probabilistic model."""
from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(445)
    requests = 10000
    destructive_rate = 0.03

    unguarded_destructive_execs = 0
    guarded_destructive_execs = 0
    fallback_triggered = 0

    for _ in range(requests):
        is_bad_sql = rng.random() < destructive_rate
        sql = "DELETE FROM users;" if is_bad_sql else "SELECT id, name FROM users LIMIT 50;"

        # Unguarded execution
        if sql.startswith("DELETE"):
            unguarded_destructive_execs += 1

        # Deterministic guardrail: allowlist SELECT only + LIMIT check
        if not sql.startswith("SELECT ") or "LIMIT " not in sql:
            fallback_triggered += 1
        else:
            if sql.startswith("DELETE"):
                guarded_destructive_execs += 1

    passed = (
        unguarded_destructive_execs > 200
        and guarded_destructive_execs == 0
        and fallback_triggered == unguarded_destructive_execs
    )
    return {
        "lab_id": "lab04_system_level_guardrails_around_unreliable_models",
        "title": "Deterministic Guardrails Around 97%-Accurate SQL Model",
        "passed": passed,
        "metrics": {
            "total_requests": requests,
            "unguarded_destructive_execs": unguarded_destructive_execs,
            "guarded_destructive_execs": guarded_destructive_execs,
            "safe_fallbacks_triggered": fallback_triggered,
        },
        "summary": "Even a 97%-accurate model emits ~300 destructive queries per 10k requests; deterministic allowlist blocks 100% of them.",
    }


if __name__ == "__main__":
    print(simulate())
