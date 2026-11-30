# Why Production AI Engineering Optimizes Cost and Tail Latency Alongside Accuracy

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mlip-serving-tradeoffs`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/cmu-mlip-s2026-home.html`
- **SHA-256:** `4d777127ebe99a696d09eeb3f997eb818d7aa5d35cda7b9a7d15b56ec94b931d`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Production deployment benchmarks p99 latency, dollars per thousand requests, and model quality jointly—using caching, routing, and distillation to meet service budgets.
2. **Why it helps:** A model that is 1% more accurate offline but 10x slower or 20x costlier breaks user interaction loops and unit economics in live traffic.
3. **Why that matters (`waiting_or_movement` limit):** Real products operate under strict human waiting budgets and unit-cost ceilings; exceeding them turns an accurate model into an unusable product.
4. **Simple picture:** A gourmet chef who takes four hours to make a slightly tastier burger losing every hungry lunch customer to a clean kitchen that serves a great burger in five minutes.
5. **Disproof test:** In an offline overnight batch job with zero interactive wait limit and tiny volume, trading 10x latency for +1% accuracy can be completely rational.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `wait`, `bill`, `fast`, `good`, `budget`
- **Question & purpose:** Why do production teams frequently ship a smaller, slightly less accurate model instead of the leaderboard winner?
- **Plain answer:** In a live product, every user click has a strict wait limit and every call adds to the monthly bill. A giant leaderboard model that is one point better on a quiz can blow the wait budget and make the product lose money. Routing easy queries to a fast, good model and saving the heavy model for hard cases hits all three targets.
- **Answer-changing condition:** For an offline overnight report where nobody is waiting and volume is tiny, spending extra compute for the top model makes sense.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Using urgent courier delivery only for critical contracts while sending regular mail for routine flyers.
- **What the analogy does NOT preserve:** Mail routing uses known document importance up front, whereas AI model routing must predict query difficulty cheaply before running the big model.
- **Unfamiliar transfer puzzle:** An e-commerce search autocomplete upgrades from a 20 ms model to a 900 ms LLM that improves offline relevance by 2%, and conversion drops 12%. Why?
- **Same mechanism:** Exceeding the interactive human wait budget destroys user utility faster than a small relevance bump adds value.

### Transfer Rubric

- **Strong:** Identifies the interactive latency budget violation and proposes caching, distilled fast models, or tiered routing evaluated on end-to-end product outcomes.
- **Partial:** Notes 900 ms is too slow without proposing multi-objective serving tradeoffs or tiered routing.
- **Misconception:** Assumes maximizing offline accuracy always maximizes real-world product value.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Tail latency (p99)** | The wait time experienced by the slowest 1% of live requests, which dominates user-perceived sluggishness. |
| **Cascaded model routing** | Handling easy requests with a cheap fast model and escalating only hard requests to a heavy model. |

### Evidence Boundaries

- **Boundaries:** Covers production serving economics from CMU MLiP Spring 2026.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/cmu-mlip-s2026-home.html: Serving under load, latency, cost, and production tradeoffs
