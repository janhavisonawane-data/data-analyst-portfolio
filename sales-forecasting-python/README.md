# Sales Forecasting — Python
Forecast daily sales 90 days ahead using trend + seasonality (Fourier) regression, benchmarked vs seasonal-naive.
**Data:** synthetic daily sales, 1,096 days (2023-2025), total ₹18.19 crore, avg ₹1.66 lakh/day.
**Verified holdout (last 90 days):** model MAPE **6.02%**, MAE ₹10,974, RMSE ₹13,351 vs naive MAPE 12.35% — model halves error.
**Forecast:** next 90 days ₹1.83 crore, avg ₹2.03 lakh/day.
Files: data/daily_sales.csv, results/holdout_predictions.csv, forecast_next_90_days.csv, metrics.json, images/forecast.png.
Run: `python src/forecast.py` (regenerates metrics from data). Synthetic/sample data only.
