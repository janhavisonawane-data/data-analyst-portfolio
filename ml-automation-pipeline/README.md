# AI/ML Full Automation Pipeline — Customer Churn Prediction

An end-to-end, fully automated machine-learning pipeline built by **Janhavi Vinod Sonawane**. One command takes deliberately messy customer data all the way to a scored retention list: it generates/ingests the data, cleans it, engineers features, trains a model, evaluates it on held-out customers, scores every customer with a churn probability and risk band, and writes a metrics file, a human-readable report and a run log — with no manual steps in between.

> **Data note:** All data in this project is synthetic/sample data created for portfolio demonstration (fixed random seed, generated inside the pipeline). No employer, organisation or client data is used, and the results are project results, not business results.

**Run it:**

```bash
python src/run_pipeline.py
```

---

## 1. What was built

| Item | Detail |
|---|---|
| Problem | Predict which customers are likely to churn so retention effort can be targeted instead of sent to everyone |
| Approach | Automated batch ML pipeline (single Python script, scheduled-run ready) |
| Model | Logistic regression implemented in NumPy (gradient descent) |
| Data | 3,025 raw synthetic customer records → 3,000 clean records; churn rate 7.47% |
| Headline result | Accuracy 86.3%, precision 0.271, recall 0.38, ROC-AUC 0.743 on 600 held-out customers |
| Business output | 75 customers flagged **High** risk for retention action |
| Automation | One command; schedule daily/weekly with cron or Windows Task Scheduler |

## 2. Architecture / pipeline flow

The whole pipeline lives in `src/run_pipeline.py` and runs six stages in sequence. Each stage logs what it did, and every stage's output is saved to disk so the run can be audited afterwards.

```text
[1] Generate / ingest dirty data
        │  data/raw_customers.csv  (3,025 rows, with injected dirt)
        ▼
[2] Data cleaning
        │  data/clean_customers.csv  (3,000 rows)
        ▼
[3] Feature engineering + standardisation
        │  9 model features, train/test split 2,400 / 600
        ▼
[4] Model training (logistic regression, gradient descent)
        ▼
[5] Evaluation on held-out test set
        │  accuracy, precision, recall, ROC-AUC, confusion matrix
        ▼
[6] Batch prediction + reporting
        ├─ results/predictions.csv   (all 3,000 customers scored + risk band)
        ├─ results/metrics.json      (machine-readable metrics)
        ├─ results/report.md         (human-readable run report)
        └─ logs/pipeline.log         (timestamped run log)
```

Design choices worth noting:

- **Reproducible:** a fixed random seed (`numpy.random.default_rng(7)`) means every run generates the same data and the same split, so results are directly comparable between runs.
- **Self-contained:** only NumPy and Pandas are required — no scikit-learn dependency — so it runs anywhere Python runs.
- **Auditable:** raw data, clean data, predictions, metrics and logs are all persisted, not just printed, so any run can be inspected or re-checked later.
- **Folder creation is automatic:** `data/`, `results/` and `logs/` are created if missing, so a fresh checkout runs without setup.

## 3. The data

3,000 synthetic customers, each with:

| Field | Meaning |
|---|---|
| `customer_id` | Unique customer identifier |
| `age` | Customer age (18–69) |
| `tenure_months` | How long the customer has been with the company (1–71 months) |
| `monthly_spend` | Monthly spend in ₹ (log-normal distribution, realistic right skew) |
| `support_tickets` | Number of support tickets raised |
| `late_payments` | Number of late payments |
| `plan` | Basic / Premium / Enterprise |
| `city` | Mumbai / Pune / Delhi / Bengaluru (kept in the output for actioning, not used as a model feature) |
| `churned` | Target label: 1 = churned, 0 = retained (7.47% churn overall) |

Churn in the synthetic data is driven by realistic behaviour: shorter tenure, more support tickets and more late payments raise churn risk, while Premium and Enterprise plans lower it. This is visible in the clean data — churned customers average 21.8 months tenure vs 37.0 for retained customers, 1.58 support tickets vs 1.20, and 1.11 late payments vs 0.67. Churn by plan: Basic 9.23%, Enterprise 6.68%, Premium 5.33%.

To prove the cleaning stage works, realistic dirt is deliberately injected into the raw file: 60 missing `monthly_spend` values, 30 impossible ages (999), 25 duplicated customer rows, and inconsistent plan casing (`premium`, `enterprise` in lower case).

## 4. Data cleaning steps

Applied automatically, in order:

1. **De-duplication** — duplicate `customer_id` rows removed (3,025 → 3,000 rows).
2. **Case standardisation** — plan names converted to title case (`premium` → `Premium`) so categories group correctly.
3. **Outlier handling** — ages above 100 treated as invalid and set to missing.
4. **Missing-value imputation** — missing `age` and `monthly_spend` filled with the column **median** (chosen over the mean because spend is right-skewed, so the median is not pulled by high spenders).
5. **Persistence + logging** — the clean dataset is saved to `data/clean_customers.csv` and the row counts and churn rate are written to the log.

## 5. Feature engineering

Nine model features are built from the clean data:

- **Numeric behaviour:** `age`, `tenure_months`, `monthly_spend`, `support_tickets`, `late_payments`
- **Plan (one-hot encoded):** `plan_Premium`, `plan_Enterprise` (Basic is the reference category, dropped to avoid redundancy)
- **Engineered features:**
  - `spend_per_tenure` = `monthly_spend / (tenure_months + 1)` — spend intensity relative to how long the customer has stayed
  - `risk_score_raw` = `support_tickets + 2 × late_payments` — a simple friction score that weights payment problems double, reflecting that late payments signal stronger disengagement than support contact

All features are **standardised** (mean 0, standard deviation 1) using statistics calculated **only on the training set**, then applied to the test set — this prevents information leaking from test customers into training and keeps the evaluation honest. Standardisation also helps gradient descent converge evenly across features measured on very different scales (₹ spend vs ticket counts).

## 6. Model

- **Algorithm:** logistic regression — chosen because it outputs a calibrated-style churn *probability* (needed for risk bands), is fast, and its behaviour is explainable to business users.
- **Implementation:** written directly in NumPy rather than imported from a library: sigmoid function, cross-entropy gradient, **800 epochs of gradient descent**, learning rate 0.1, with **L2 regularisation** (0.01) to keep weights small and reduce overfitting.
- **Split:** 2,400 customers (80%) train the model; 600 customers (20%) are held out completely and used only for evaluation.
- **Decision threshold:** a customer is classified "predicted churn" at probability ≥ **0.15**, deliberately lower than the usual 0.50. Because only 7.47% of customers churn, a 0.50 threshold would flag almost nobody; 0.15 trades some precision for much better recall of at-risk customers, which is the right trade when a retention offer is cheap compared with losing a customer.

## 7. Evaluation metrics (verified run, 600 held-out customers)

| Metric | Value | What it means here |
|---|---|---|
| Accuracy | **86.3%** (0.863) | Overall correct predictions |
| Precision | **0.271** | Of customers flagged as churn risks, 27.1% truly churned |
| Recall | **0.38** | The model catches 38% of customers who actually churn |
| ROC-AUC | **0.743** | Ranking quality: a churned customer scores higher than a retained one 74.3% of the time — clearly better than chance (0.50) |
| Test set | 600 customers (50 churned, 550 retained) | Held out from training |

Confusion matrix at the 0.15 threshold:

|  | Predicted retained | Predicted churn |
|---|---|---|
| **Actually retained (550)** | 499 true negatives | 51 false positives |
| **Actually churned (50)** | 31 false negatives | 19 true positives |

**Honest reading of these numbers:** with a 7.47% churn rate, accuracy alone is flattering (predicting "nobody churns" would already score ~92% on this test set while catching zero churners). The meaningful numbers are ROC-AUC 0.743 — the model genuinely separates churners from retained customers — and the precision/recall balance at the chosen threshold: the retention team contacts 70 flagged test customers to reach 19 of the 50 true churners. That is a usable targeting list, not a perfect oracle, and the README and report present it that way.

## 8. Risk bands — the business output

After evaluation, the trained model scores **all 3,000 customers** and assigns a risk band from the churn probability:

| Risk band | Probability | Customers | Suggested action |
|---|---|---|---|
| **Low** | < 0.10 | 2,299 | No action; normal engagement |
| **Medium** | 0.10 – 0.25 | 626 | Monitor; low-cost nudges (email/app offers) |
| **High** | > 0.25 | **75** | Priority retention: personal outreach, save offer, service review |

`results/predictions.csv` contains one row per customer — `customer_id`, `plan`, `city`, `churn_probability`, `risk_band` — so the High band can be handed straight to a retention/CRM team or loaded into Power BI/Excel as a call list. Keeping `plan` and `city` in the output (even though city is not a model feature) makes the list immediately actionable by segment and region.

## 9. Automation and logging

- **Single command:** `python src/run_pipeline.py` runs generation → cleaning → features → training → evaluation → prediction → reporting end to end, in seconds.
- **Scheduling:** because it is one command with no interaction, it can be scheduled as-is — e.g. cron on Linux (`0 7 * * * cd <project> && python src/run_pipeline.py` for a daily 7 AM retention list) or Windows Task Scheduler. In a real deployment the data-generation stage would be swapped for a database/CRM extract; every later stage stays the same.
- **Logging:** `logs/pipeline.log` records timestamped INFO entries for each stage — raw rows generated, clean rows and churn rate after cleaning, model training completion, and the full final metrics — so a failed or odd run can be diagnosed from the log alone.
- **Outputs every run:** `data/raw_customers.csv`, `data/clean_customers.csv`, `results/predictions.csv`, `results/metrics.json`, `results/report.md`, `logs/pipeline.log`.

## 10. How to run

```bash
# from the ml-automation-pipeline folder
pip install numpy pandas        # only dependencies
python src/run_pipeline.py      # runs the full pipeline
cat results/report.md           # read the run summary
```

Expected console output (metrics JSON): raw 3,025 → clean 3,000 rows, churn 7.47%, accuracy 0.863, precision 0.271, recall 0.38, ROC-AUC 0.743, 75 high-risk customers.

## 11. Business use

- **Retention targeting:** a weekly High-risk list (75 customers here) for calls/offers, instead of blanket discounts to everyone.
- **Early-warning MIS:** churn rate, risk-band counts and model metrics tracked run over run to spot deterioration early.
- **Service improvement:** support tickets and late payments are strong drivers — reducing ticket backlog and payment friction attacks churn at the source.
- **Plan strategy:** Basic-plan churn (9.23%) is nearly double Premium (5.33%), supporting upgrade offers for at-risk Basic customers.
- **Freelance/client reuse:** the same pattern — messy extract in, scored list + report out, on a schedule — applies directly to loan-default watchlists, HR attrition flags and sales-drop alerts.

## 12. Limitations

- **Synthetic data:** patterns were designed into the data, so real-world performance will differ; the pipeline structure, not the exact metrics, is the transferable part.
- **Single simple model:** logistic regression only — no comparison against random forest/gradient boosting, and no hyperparameter search.
- **No cross-validation:** one train/test split, so metric estimates carry split-to-split variance; the fixed seed makes this run reproducible but not variance-free.
- **Class imbalance handled only by threshold:** no class weighting, resampling or SMOTE; precision (0.271) reflects the low base rate.
- **Batch, not real-time:** scoring happens per run, not per event; no API or streaming.
- **No model persistence/versioning:** the model is retrained each run and not saved as an artefact; no drift monitoring on inputs or scores.
- **Limited features:** no recency/frequency transaction history, product usage, or complaint text — all of which would likely lift recall.

## 13. Future improvements

1. Compare logistic regression with random forest / gradient boosting and pick by ROC-AUC and recall at a fixed contact budget.
2. Add cross-validation and probability calibration so risk bands map to true churn rates.
3. Add recency, frequency and monetary (RFM) features from transaction history.
4. Save/version the trained model and add data-drift checks between runs.
5. Replace synthetic generation with a SQL/CRM extract and publish the High-risk list to Power BI/Excel automatically.
6. Tune the threshold to a business cost model (cost of offer vs value of a saved customer) instead of a fixed 0.15.
7. Add automated tests for the cleaning rules and alerting (email/Teams) when the High-risk count spikes.

---

*Part of Janhavi Vinod Sonawane's data portfolio: https://github.com/janhavisonawane-data/data-analyst-portfolio*
