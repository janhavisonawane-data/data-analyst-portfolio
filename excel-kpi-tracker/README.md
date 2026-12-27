# Excel KPI Tracker
**Synthetic data** (seed 3) — 24 months (2024–2025) × 4 categories, 96 rows.

Open **`Excel_KPI_Tracker.xlsx`**:
- **Dashboard** — KPI cards with live formulas (revenue, orders, AOV, return rate, new customers, months on track) + monthly revenue-vs-target line chart and orders bar chart.
- **KPI_Tracker** — monthly actual vs target using `SUMIFS`, variance %, return rate, `IF` status (On Track / Watch / At Risk), conditional formatting (red/green variance, data bars, colour scale).
- **Data** — pivot-ready table (filters, frozen panes). Try Insert → PivotTable.
- **README** sheet inside workbook.

## Verified numbers
Total revenue **₹11,22,41,020 (₹11.22 crore)**, orders **41,305**, AOV **₹2,717**, return rate **4.00%**, months on track **8/24**, best month **2024-01 (₹69,73,998)**.
Formulas, charts (2) and conditional formatting (3 rules) verified by reopening the workbook with openpyxl. Note: summary tables use SUMIFS formulas; native PivotTables can be inserted from the Data sheet in Excel.

## Rebuild
```bash
python src/build_workbook.py
```
