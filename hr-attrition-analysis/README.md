# HR Attrition Analysis (Python + Power BI-ready)
**Synthetic data** (seed 11, `src/generate_data.py`) — 1,800 employees, 5 departments.

## Key findings (verified run)
- Attrition **19.78%** (356 employees). Highest: Operations **22.3%**, Sales **21.3%**; lowest Finance **15.9%**.
- Overtime employees leave at **28.2%** vs **16.3%** without overtime.
- Satisfaction 1/5 → **32.5%** attrition vs 5/5 → **9.6%**. Peak risk tenure band **1–3 years (23.7%)**.
- Leavers earn less on average (₹41,475 vs ₹44,520/month).
- Logistic regression (NumPy, 80/20 split): accuracy **0.761**, precision **0.611**, recall **0.122**, ROC-AUC **0.693**. Top drivers: job satisfaction, work-life balance, overtime, salary, distance.

## Power BI
`powerbi/dax_measures.txt` (8 DAX measures) + `powerbi/build_guide.md` (2-page dashboard). No .pbix included — build from guide using `data/hr_employees.csv`.

## Run
```bash
python src/generate_data.py
python src/hr_attrition_analysis.py
```
Chart: `images/attrition_department_overtime.png`; tables in `results/`.
