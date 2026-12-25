# Deterministic Wrappers Contain Inevitable Errors From Probabilistic Models

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `Safety`, `responsible AI (including safety, security, fairness, explainability)`, `consider system-level requirements such as safety, security, privacy, fairness, and usability`).
- **Prior Concept Packet:** `analysis/why-ladder/system-level-guardrails-around-unreliable-models.json` (`id: course_concept:mlip-system-safety-architecture`, `fundamental_limit: boundary_constraint`).
- **Verification Lab:** `labs/lab04_system_level_guardrails_around_unreliable_models.py`

## Why Can We Never Rely on Model Accuracy Alone for Product Safety?

Statistical and language models are inherently probabilistic. Even a `99%` accurate model makes `10,000` mistakes per million requests, so dependable products require hard system-level boundaries rather than waiting for a `100%` accurate model.

1. **What changed:** System-level AI engineering treats probabilistic models as untrusted parts wrapped by deterministic rule checks, safe fallbacks, circuit breakers, and reversible actions.
2. **Why it helps:** Deterministic wrappers limit the blast radius of every inevitable mistake, stopping rare bad outputs from causing permanent data loss or safety failures.
3. **Why that matters (`boundary_constraint`):** Lifting model accuracy from `98%` to `99%` never reaches `100%` reliability, so safety guarantees must come from surrounding code rather than model perfection.
4. **Concrete picture:** Adding a mechanical over-temperature shutoff switch to an oven so that even if the control chip glitches, the house never catches fire.
5. **Disproof test:** Feeding a deliberately harmful model output into the system should trigger a safe fallback or human review rather than corrupting the database.

## Deterministic Verification Evidence (`labs/lab04_system_level_guardrails_around_unreliable_models.py`)
- Across `10,000` simulated requests to a `97%`-accurate SQL-generating model (`labs/lab04_system_level_guardrails_around_unreliable_models.py`), an unguarded path executes `295` destructive queries (`unguarded_destructive_execs: 295`).
- Wrapping the model with a deterministic read-only allowlist blocks `100%` of them (`guarded_destructive_execs: 0`) and triggers `295` safe fallbacks.

## Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Safety` lecture, `Behavioral Model Testing`, and system-level requirements for safety, security, privacy, fairness, and usability.
- **Scope Boundary:** Mechanical and SQL checks are straightforward to enforce deterministically, whereas open-ended text outputs require domain-specific rules (schema checks, tool-permission allowlists, and rate or cost caps).
