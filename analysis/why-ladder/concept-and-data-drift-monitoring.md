# Why Static Offline Accuracy Decays Under Shifting Live Traffic

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mlip-drift-monitoring`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cmu-mlip-s2026-home.html`
- **SHA-256:** `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Production monitoring tracks both input distribution shifts and delayed ground-truth telemetry (plus shadow/canary rollouts) instead of relying on pre-launch test accuracy.
2. **Why it helps:** Catching input shifts or rising proxy-vs-outcome gaps early triggers retraining or fallback rules before degraded predictions compound into business loss.
3. **Why that matters (`sample_support` limit):** Every offline test set is a frozen snapshot of the past; as user behavior, prices, or adversaries evolve, past sample support stops covering live reality.
4. **Simple picture:** Navigating a river with last summer's depth chart after a spring flood moved every sandbar.
5. **Disproof test:** If input distributions stay stationary and the relationship between inputs and outcomes never changes, a one-time offline test set remains valid indefinitely.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `world`, `past`, `shift`, `watch`, `stale`
- **Question & purpose:** Why does a model that worked reliably in January often fail quietly by July even when nobody touched the code?
- **Plain answer:** Every model learns from a snapshot of the past world. When seasons, customers, or attackers shift, live inputs move into territory the model rarely saw before. Without a continuous watch on fresh inputs and real outcomes, stale models degrade silently while dashboards look green.
- **Answer-changing condition:** In a stable physical factory where parts and lighting never change, a model stays accurate far longer without retraining.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Using a five-year-old traffic timetable after a new bridge opens and reroutes half the city's commuters.
- **What the analogy does NOT preserve:** Bridge openings are obvious public events, whereas concept drift in online traffic often happens gradually across dozens of subtle subpopulations.
- **Unfamiliar transfer puzzle:** A spam filter trained on 2024 emails sees accuracy fall from 97% to 71% over six months with no software changes. Why did offline validation fail to warn the team?
- **Same mechanism:** Adversarial spammers shift input patterns away from the frozen training distribution; live telemetry and sliced drift monitoring are required.

### Transfer Rubric

- **Strong:** Identifies distribution/concept drift away from historical sample support and sets up live input-shift monitors plus delayed ground-truth feedback sampling.
- **Partial:** Suggests retraining on a schedule without specifying drift telemetry or outcome monitoring.
- **Misconception:** Thinks high offline accuracy guarantees permanent production reliability.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Data drift vs concept drift** | Change in incoming input frequencies versus change in the true input-to-outcome rule itself. |
| **Telemetry & canary monitoring** | Tracking live input distributions and real outcomes on a small traffic slice before full rollout. |

### Evidence Boundaries

- **Boundaries:** Covers production drift monitoring from CMU MLiP Spring 2026; input drift alerts can also fire on harmless shifts that do not hurt accuracy.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/cmu-mlip-s2026-home.html: Monitoring, operations, and model maintenance in production
