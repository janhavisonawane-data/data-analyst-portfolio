# AI/ML Full Automation Pipeline — Customer Churn
End-to-end automated pipeline in one command: `python src/run_pipeline.py`
Steps: generate/ingest dirty data -> cleaning (dedup, missing values, outliers, case fixes) -> feature engineering -> train/test split -> logistic regression training -> evaluation -> batch predictions with risk bands -> metrics.json + report.md + logs/pipeline.log.
**Verified run:** raw 3,025 rows -> clean 3,000, churn 7.47%, accuracy **86.3%**, precision 0.271, recall 0.38, **ROC-AUC 0.743**, 75 high-risk customers flagged.
Schedule daily with cron/Task Scheduler running the same command. Synthetic/sample data only.
