# Why Reliable AI Products Wrap Probabilistic Models Inside Deterministic Guardrails

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mlip-system-safety-architecture`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cmu-mlip-s2026-home.html`
- **SHA-256:** `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** System-level AI engineering designs non-deterministic models as untrusted subcomponents wrapped by deterministic validators, fallback paths, circuit breakers, and undoable actions.
2. **Why it helps:** Even a 99% accurate model fails 10,000 times per million requests; deterministic wrappers bound the blast radius of every inevitable mistake.
3. **Why that matters (`boundary_constraint` limit):** Improving a model from 98% to 99% never reaches 100% reliability, so product safety must come from system architecture rather than model perfection.
4. **Simple picture:** Putting an automatic over-temperature shutoff switch on a smart oven so even if the software glitches, the house never burns down.
5. **Disproof test:** Injecting a deliberately wrong model output into a well-architected system should trigger a safe fallback or human review rather than corrupting the database.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `mistake`, `wrap`, `rule`, `safe`, `limit`
- **Question & purpose:** How can you ship a safe, dependable product built around an AI model that will always make occasional mistakes?
- **Plain answer:** No matter how smart a model gets, it will still make an occasional mistake across millions of requests. Instead of waiting for perfection, wrap the model inside strict software rules that check outputs, limit damage, and fall back to a safe default when unsure. System design turns an imperfect part into a dependable whole.
- **Answer-changing condition:** If a product exposes irreversible, high-stakes actions with zero rule checks or fallback path, even a tiny error rate causes severe harm.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Aviation checklists and mechanical stall warnings that keep flights safe even when an instrument or pilot slips.
- **What the analogy does NOT preserve:** Mechanical stall switches rely on simple physics, whereas validating open-ended text or agent actions requires careful domain-specific invariants.
- **Unfamiliar transfer puzzle:** An LLM SQL assistant writes correct queries 97% of the time, but 3% of the time writes a destructive DELETE or slow full-table scan. How should the product architecture make it safe to ship today?
- **Same mechanism:** Deterministic database permissions (read-only role), query cost caps, and AST checks bound the blast radius of model errors.

### Transfer Rubric

- **Strong:** Wraps the LLM in a read-only DB role, deterministic SQL parser/whitelist, row/timeout caps, and safe error fallback rather than trusting prompt wording.
- **Partial:** Suggests prompting the model not to run DELETE without adding deterministic enforcement.
- **Misconception:** Believes raising model accuracy from 97% to 99.5% removes the need for system guardrails.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Deterministic guardrail** | A hard code-enforced check or permission limit that cannot be bypassed by probabilistic model errors. |
| **Graceful degradation / fallback** | A safe default path invoked automatically when model confidence or output checks fail. |

### Evidence Boundaries

- **Boundaries:** Covers system-level assurance from CMU MLiP Spring 2026.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/cmu-mlip-s2026-home.html: Architecture, safety, and assurance for ML/LLM systems
