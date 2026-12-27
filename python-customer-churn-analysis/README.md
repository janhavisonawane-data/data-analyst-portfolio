# Python Project: Customer Churn Analysis & Prediction

**Tools:** Python, Pandas, NumPy, Matplotlib, Scikit-learn  
**Data:** 800 customers with tenure, order frequency, spend, recency and returns

## Business problem
Acquiring a new customer costs more than keeping one. This project finds which customers are likely to churn so the business can target retention offers instead of discounting everyone.

## What I did
- Cleaned and explored customer behaviour data (`src/churn_analysis.py`)
- Compared churned vs retained customers by segment, city, recency, frequency and spend
- Trained a Logistic Regression model and evaluated it with accuracy, precision, recall and ROC-AUC
- Saved charts to `images/` and a metrics summary to `results/metrics.txt`

## Key findings
- Overall churn rate: **6.2%**
- Customers who have not ordered for a long time and new-segment customers churn the most
- Frequent, high-spend and Premium customers are the most loyal — protect them with early access, not blanket discounts
- Retention focus: win-back offers for inactive customers, onboarding support for new customers

## How to run
```bash
pip install pandas numpy matplotlib scikit-learn
python src/churn_analysis.py
```

**Model result:** ROC-AUC 0.785, recall 0.667 — the model catches about two-thirds of churners, good enough to build a targeted win-back list.
