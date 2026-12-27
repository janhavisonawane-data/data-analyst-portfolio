# E-commerce Funnel Analysis (SQL)
**Synthetic data** (seed 42, generated in `src/generate_data.py`) — not real company data.

15,000 sessions / 25,311 events across view_product → add_to_cart → begin_checkout → purchase (2025).

## Key findings (verified by running all 10 queries)
- Overall conversion **13.54%** (2,031 purchases); biggest drop-off is view→cart (**35.42%** step conversion, 9,687 sessions lost).
- Desktop converts **17.69%** vs Mobile **11.89%**; mobile cart abandonment **64.57%**.
- Email traffic converts best (**20.40%**, ₹533 revenue/session, rank 1); Social worst (**11.34%**).
- Best combo: Desktop + Email **25.00%**. Avg view-to-purchase time **30.1 minutes**. Revenue **₹51,14,695**.

## Skills
CTEs, window functions (`LAG`, `RANK`), conditional aggregation (`COUNT DISTINCT CASE`), `HAVING`, date functions, funnel/drop-off analysis.

## Run
```bash
python src/generate_data.py
python src/run_queries.py   # writes results/01..10_result.csv
```
Files: `src/schema.sql`, `src/analysis_queries.sql` (10 queries), `data/funnel_events.csv`, `results/`.
