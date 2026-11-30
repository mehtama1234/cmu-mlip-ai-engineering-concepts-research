# Why-Ladder & MML First-Principles Briefs

- **Total briefs:** 6
- **Review status:** `draft_awaiting_meaning_review` (6)
- **Fundamental limits:** `sample_support` (2), `feedback_or_delay` (1), `waiting_or_movement` (1), `boundary_constraint` (1), `information` (1)

> Draft briefs remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until a human runs `python3 scripts/why_ladder.py review <packet.json> --decision accept`.

## Flagship (6)

| Topic | Brief | Fundamental Limit | Source | Status |
|---|---|---|---|---|
| Why Static Offline Accuracy Decays Under Shifting Live Traffic | [concept-and-data-drift-monitoring.md](concept-and-data-drift-monitoring.md) | `sample_support` | `raw-material/sources/cmu-mlip-s2026-home.html` | `draft_awaiting_meaning_review` |
| Why Retraining Only on Your Own Model's Past Decisions Creates Blind Echo Chambers | [feedback-loops-and-selection-bias.md](feedback-loops-and-selection-bias.md) | `feedback_or_delay` | `raw-material/sources/cmu-mlip-s2026-home.html` | `draft_awaiting_meaning_review` |
| Why Production AI Engineering Optimizes Cost and Tail Latency Alongside Accuracy | [latency-cost-quality-serving-tradeoff.md](latency-cost-quality-serving-tradeoff.md) | `waiting_or_movement` | `raw-material/sources/cmu-mlip-s2026-home.html` | `draft_awaiting_meaning_review` |
| Why Overall Average Accuracy Hides Catastrophic Failures on Critical Subgroups | [sliced-evaluation-and-fairness.md](sliced-evaluation-and-fairness.md) | `sample_support` | `raw-material/sources/cmu-mlip-s2026-home.html` | `draft_awaiting_meaning_review` |
| Why Reliable AI Products Wrap Probabilistic Models Inside Deterministic Guardrails | [system-level-guardrails-around-unreliable-models.md](system-level-guardrails-around-unreliable-models.md) | `boundary_constraint` | `raw-material/sources/cmu-mlip-s2026-home.html` | `draft_awaiting_meaning_review` |
| Why Separate Code Paths for Training and Serving Silently Corrupt Live Predictions | [training-serving-skew.md](training-serving-skew.md) | `information` | `raw-material/sources/cmu-mlip-s2026-home.html` | `draft_awaiting_meaning_review` |
