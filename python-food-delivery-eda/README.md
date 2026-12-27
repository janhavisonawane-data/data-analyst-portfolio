# Food Delivery Orders EDA (Python)
**Synthetic data** (seed 7, `src/generate_data.py`) — 10,000 orders, 5 Indian cities, 7 cuisines, 2025.

## Key findings (verified run)
- Delivered **9,687** orders, cancelled **3.13%**; revenue **₹33,77,079**, AOV **₹349** (median ₹318).
- Peak hour **20:00** (1,137 orders); lunch+dinner peaks show slowest delivery (~43 mins) and lowest ratings.
- Avg delivery **39.4 mins**, **27.4%** over 45 mins; delivery time vs rating correlation **-0.362**.
- North Indian = top revenue (₹8,86,627); Pizza = highest AOV (**₹502**). Mumbai = top city revenue but slowest delivery (**42.1 mins**).
- UPI = **54.8%** of delivered orders. Higher discounts cut AOV (₹403 at 0% → ₹245 at 40%).

## Skills
Pandas groupby/aggregation, datetime features, correlation, Matplotlib charts, KPI reporting.
Charts: `images/orders_hour_cuisine.png`, `images/delivery_rating_city_aov.png`. Tables in `results/`.

## Run
```bash
python src/generate_data.py
python src/food_delivery_eda.py
```
