---
course: cmu-mlip-ai-engineering-concepts-research
fundamental_limit: sample_support
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# Machine Learning in Production From First Principles

> Building a reliable AI product is mostly data plumbing, drift monitoring, and rollback discipline — because models trained on yesterday's clean table decay quietly in live traffic.

## Live Data Drift Breaks Models That Scored High in Offline Tests
<!-- section:core -->
*A model's offline test score is a snapshot of the past; in real production, user habits, upstream tables, and world conditions shift every week.*

**The Question:** Why do machine learning models that pass every offline accuracy test silently lose value or cause real harm weeks after launching into production?

In a classroom or offline test, the dataset sits still and clean labels are already attached. In a live company, upstream teams rename columns, customer habits shift over seasons, and the model's own actions change what data comes in next. Without strict input checks, shadow testing on real traffic, clear feedback tracking, and instant fallback to a simple rule when quality dips, a once-accurate model quietly degrades until customers complain.

## Five Whys: From High Offline Scores Down to Production Drift Limits
<!-- section:whys -->
*Five steps from clean lab benchmarks down to real-world operational decay.*

1. **Why do models that score cleanly in offline tests fail weeks after launch?**
   Live user traffic, sensor calibration, and upstream data tables change over time, pushing inputs outside the patterns the model learned.
2. **Why do teams often miss this decay for weeks?**
   True outcome labels — like whether a loan defaulted or a customer churned — arrive days or months late, while the model keeps printing confident numbers every second.
3. **Why does silently swapping a broken upstream feature with zeros wreck live predictions?**
   Missing values disguised as normal numbers look valid to the math while flipping real risk scores silently.
4. **Why do shadow rollouts, strict input schemas, and fast fallbacks prevent production disasters?**
   Checking incoming data shapes catches broken pipes immediately, shadow runs compare new models on real traffic safely, and simple fallbacks keep service running during incidents.
5. **What hard limit sits at the bottom?**
   Past training samples never cover every future shift: production reliability requires continuous live monitoring, controlled rollouts, and hard operational fallbacks.

## Where Production ML Engineering Works — and Where It Stops
<!-- section:boundary -->
*The exact boundary between automated monitoring and real-world change.*

- **What Works Today:** Strict data-shape contracts, shadow deployments, sliced error monitoring across user groups, automated rollback triggers, and clear version provenance.
- **Physical Reality:** If a currency field switches from dollars to cents upstream without a schema check, a pricing model instantly misprices every order until an automated range guard blocks it.
- **Where This Rule Stops:** Automated input monitors catch shifted distributions, yet when customer preferences genuinely invert without obvious input shifts, only real delayed outcome checks reveal the change.
- **What Would Prove This Wrong:** If static models deployed without data validation, monitoring, or retraining maintained steady real-world accuracy over years of shifting markets, production engineering would not matter.

*Draft under human review.*
