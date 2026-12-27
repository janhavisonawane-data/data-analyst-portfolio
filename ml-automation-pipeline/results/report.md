# Automated ML Pipeline Report
Generated: 2026-12-27 11:42

- Raw rows: 3025 -> clean rows: 3000
- Churn rate: 7.47%
- Accuracy: 0.863 | Precision: 0.271 | Recall: 0.38 | ROC-AUC: 0.743
- High-risk customers flagged: 75

Pipeline steps automated: data generation/ingestion, cleaning (dedup, missing, outliers, case), feature engineering, train/test split, logistic regression training, evaluation, batch prediction, report + logs. Schedule with cron/Task Scheduler: `python src/run_pipeline.py`
