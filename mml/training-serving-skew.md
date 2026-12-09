# Why Separate Code Paths for Training and Serving Silently Corrupt Live Predictions

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** path, clean, live, match, silent

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can a model that aced every offline test suddenly make terrible guesses in production even when the world has not changed?

Teams often clean training data with one script and clean live traffic with a second fast script. Tiny differences, like how missing blanks or time zones are filled, shift the live numbers out of alignment. Because the model never throws a crash error, silent failure spreads until both paths share one exact match. If both training and live serving run the same versioned code, this silent mismatch vanishes.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Feature stores and shared transformation libraries execute the exact same preprocessing code and point-in-time joins in both offline training and online serving.
2. **Why it helps:** Eliminating duplicate preprocessing implementations prevents subtle discrepancies (null defaults, timezone rounding, unit conversions) from feeding the live model inputs it never saw in training.
3. **Why that matters:** A model has no way to raise a syntax error when an input feature silently shifts units; it simply outputs confident garbage.
4. **Simple picture:** Training a pilot in a simulator whose altimeter reads feet while the real cockpit altimeter reads meters: the controls look identical, yet every decision is off by 3x.
5. **What would disprove it:** Log raw serving inputs and replay them through the offline training pipeline: any mismatch between logged online features and replayed offline features exposes active skew.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Measuring cake ingredients with metric spoons during practice and US cups on wedding day without noticing the recipe labels changed.
- **Where the analogy breaks:** Baking skew shows up immediately in one cake, whereas live software pipelines can serve millions of subtly degraded predictions before anyone notices.
- **Boundary / counterexample:** Zero code skew guarantees identical feature computation for a given input, but real-world distribution drift still occurs over time.
- **Transfer puzzle:** A fraud model trained on Python-normalized timestamps (UTC) is deployed in a Java service that sends local server time, and accuracy drops 18% overnight with zero server exceptions. *What caused the drop, and how do you prevent it permanently?*
  - *Strong answer:* Identifies training-serving skew from duplicated preprocessing and fixes it with a single shared transform artifact plus logged-feature parity tests.
  - *Common misconception:* Assumes zero HTTP 500 errors means the ML pipeline is healthy.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Training-serving skew** (mismatch between how features are computed offline versus live), **Feature parity test** (automated check confirming live logged features match offline replayed features)
- **Source:** `raw-material/sources/cmu-mlip-s2026-home.html` (SHA-256: `4d777127ebe99a69…`)
- **What proof does not establish:** Does not prevent external world drift when user behavior changes over time.
