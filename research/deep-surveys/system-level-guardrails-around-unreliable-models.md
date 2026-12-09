# Deep Survey: System-Level Guardrails Around Unreliable Models

## Provenance & Inspection Scope
- **Primary Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`, `selected_sections_read`: `Safety`, `responsible AI (including safety, security, fairness, explainability)`, `consider system-level requirements such as safety, security, privacy, fairness, and usability`).
- **Prior Concept Packet:** `analysis/why-ladder/system-level-guardrails-around-unreliable-models.json` (`id: course_concept:mlip-system-safety-architecture`, `fundamental_limit: boundary_constraint`).

## 1. Core Mechanism & Why-Ladder Analysis
Statistical models and LLMs are inherently probabilistic. Even a 99% accurate model produces 10,000 errors per million requests. Building a dependable product therefore requires system-level containment rather than waiting for a 100% accurate model.

1. **What changed:** System-level AI engineering designs non-deterministic models as untrusted subcomponents wrapped by deterministic validators, fallback paths, circuit breakers, and undoable actions.
2. **Why it helps:** Deterministic wrappers bound the blast radius of every inevitable mistake, preventing rare model errors from causing irreversible data loss or safety failures.
3. **Why that matters (`boundary_constraint`):** Raising model accuracy from 98% to 99% never reaches 100% reliability, so product safety must come from system architecture rather than model perfection.
4. **Simple picture:** Putting an automatic over-temperature shutoff switch on a smart oven so even if the software glitches, the house never burns down.
5. **Disproof test:** Injecting a deliberately wrong model output into a well-architected system should trigger a safe fallback or human review rather than corrupting the database.

## 2. Course Context & Boundaries
- **CMU MLiP Spring 2026 Anchors:** `Safety` lecture, `Behavioral Model Testing`, and system-level requirements for safety, security, privacy, fairness, and usability.
- **Scope Boundary:** Mechanical/SQL guardrails are straightforward to enforce deterministically, whereas open-ended natural-language outputs require domain-specific invariants (schema checks, tool-permission allowlists, rate/cost caps).

## 3. Deterministic Verification Link
- **Lab:** `labs/lab04_system_level_guardrails_around_unreliable_models.py` simulates 10,000 requests to a 97%-accurate SQL-generating model with vs. without deterministic AST/read-only guardrails, verifying zero destructive executions when wrapped.
