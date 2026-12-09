# Why Static Offline Accuracy Decays Under Shifting Live Traffic — Clean Companion Writeup

> **Domain:** `cmu-mlip-ai-engineering-concepts-research` · **Fundamental Limit:** `sample_support` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does a model that worked reliably in January often fail quietly by July even when nobody touched the code?

Every model learns from a snapshot of the past world. When seasons, customers, or attackers shift, live inputs move into territory the model rarely saw before. Without a continuous watch on fresh inputs and real outcomes, stale models degrade silently while dashboards look green. In a stable factory where parts and lighting never change, a model stays accurate far longer.

## 2. 5-Rung Why-Ladder
1. **What changed:** Production monitoring tracks both input distribution shifts and delayed ground-truth telemetry (plus shadow/canary rollouts) instead of relying on pre-launch test accuracy.
2. **Why it helps:** Catching input shifts or rising proxy-vs-outcome gaps early triggers retraining or fallback rules before degraded predictions compound into business loss.
3. **Why that matters:** Every offline test set is a frozen snapshot of the past; as user behavior, prices, or adversaries evolve, past sample support stops covering live reality.
4. **Simple picture:** Navigating a river with last summer's depth chart after a spring flood moved every sandbar.
5. **What would disprove it:** If input distributions stay stationary and the relationship between inputs and outcomes never changes, a one-time offline test set remains valid indefinitely.

## 3. Analogy & Where It Breaks
- **Familiar example:** Using a five-year-old traffic timetable after a new bridge opens and reroutes half the city's commuters.
- **Where it breaks:** Bridge openings are obvious public events, whereas drift in online traffic often happens gradually across dozens of subtle subpopulations.

## 4. Active-Recall Transfer Check
- **Scenario:** A spam filter trained on 2024 emails sees accuracy fall from 97% to 71% over six months with no software changes.
- **Question:** *Why did offline validation fail to warn the team, and what monitoring would catch this early?*
- **Strong answer:** Identifies distribution/concept drift away from historical sample support and sets up live input-shift monitors plus delayed ground-truth feedback sampling.
- **Common misconception:** Thinks high offline accuracy guarantees permanent production reliability.
