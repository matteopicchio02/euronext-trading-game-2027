# Dated candidate price reviews

Start with the [latest review](latest.md) or its [structured output](latest.json). Each report records the market session, source and the research status defined in the [active public review rules](../../data/price_review_levels_2026-12-08.json). A price threshold prompts a thesis review. The November reconciliation identifies Ahold as a held position.

The [market workflow](../../.github/workflows/market_watch_23.yml) publishes both reports together. The [manual review](../../.github/workflows/candidate_price_review.yml) produces a separate artifact. A prior session or a lower-priority data source for the same day cannot replace a verified current report.


From 8 December, Ahold is held at 37 confirmed shares; the [new price review rules](../../data/price_review_levels_2026-12-08.json) preserve its held-position status. The [8 December price review](2026-12-08.md) uses completed closes for both entries.
