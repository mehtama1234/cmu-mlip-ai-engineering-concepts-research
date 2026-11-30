# Why Separate Code Paths for Training and Serving Silently Corrupt Live Predictions

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mlip-training-serving-skew`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cmu-mlip-s2026-home.html`
- **SHA-256:** `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Feature stores and shared transformation libraries execute the exact same preprocessing code and point-in-time joins in both offline training and online serving.
2. **Why it helps:** Eliminating duplicate preprocessing implementations prevents subtle discrepancies (null defaults, timezone rounding, unit conversions) from feeding the live model inputs it never saw in training.
3. **Why that matters (`information` limit):** A model has no way to raise a syntax error when an input feature silently shifts units; it simply outputs confident garbage.
4. **Simple picture:** Training a pilot in a simulator whose altimeter reads feet while the real cockpit altimeter reads meters: the controls look identical, yet every decision is off by 3x.
5. **Disproof test:** Log raw serving inputs and replay them through the offline training pipeline: any mismatch between logged online features and replayed offline features exposes active skew.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `path`, `clean`, `live`, `match`, `silent`
- **Question & purpose:** Why can a model that aced every offline test suddenly make terrible guesses in production even when the world has not changed?
- **Plain answer:** Teams often clean training data with one script and clean live traffic with a second fast script. Tiny differences—like how missing blanks or time zones are filled—shift the live numbers out of alignment. Because the model never throws a crash error, silent failure spreads until both paths share one exact match.
- **Answer-changing condition:** If both training and live serving run the exact same versioned code and verify logged inputs against offline replays, this silent mismatch vanishes.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Measuring cake ingredients with metric spoons during practice and US cups on wedding day without noticing the recipe labels changed.
- **What the analogy does NOT preserve:** Baking skew shows up immediately in one cake, whereas live software pipelines can serve millions of subtly degraded predictions before anyone notices.
- **Unfamiliar transfer puzzle:** A fraud model trained on Python-normalized timestamps (UTC) is deployed in a Java service that sends local server time. Accuracy drops 18% overnight with zero server exceptions. What happened?
- **Same mechanism:** Separate offline and online preprocessing paths introduced silent feature skew.

### Transfer Rubric

- **Strong:** Identifies training-serving skew from duplicated preprocessing and fixes it with a single shared transform artifact plus logged-feature parity tests.
- **Partial:** Spots the timezone bug without proposing shared transforms or parity replay monitoring.
- **Misconception:** Assumes zero HTTP 500 errors means the ML pipeline is healthy.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Training-serving skew** | Mismatch between how features are computed during offline training versus live online inference. |
| **Feature parity test** | Automated check confirming online logged features equal offline replayed features for the same raw event. |

### Evidence Boundaries

- **Boundaries:** Covers pipeline skew from CMU MLiP Spring 2026; real-world distribution drift still occurs even with zero code skew.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/cmu-mlip-s2026-home.html: Production ML pipelines, data quality, and deployment
