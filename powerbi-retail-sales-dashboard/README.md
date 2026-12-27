# Power BI Project: Retail Sales Dashboard

**Tools:** Power BI Desktop, DAX, star-schema data modelling  
**Data:** 6,000 orders · 800 customers · 25 products · Jan 2024–Dec 2025

## Business problem
Management needs one dashboard to track revenue, profit, orders, returns and growth — by month, category, city and payment method — instead of reading raw Excel files.

## Dashboard pages
1. **Executive Overview** — KPI cards (Revenue, Profit, Orders, AOV, Return %), monthly trend, category and city charts
2. **Product Performance** — top products, category margin, discount impact
3. **Customer Insights** — segment performance, repeat customers, top customers
4. **Returns & Payments** — return rate by category, payment-method share (UPI first)

## Headline numbers
- Revenue **₹4.75 crore** · Profit **₹1.53 crore** · AOV **₹8,422** · Return rate **4.0%**
- Top category: **Home & Kitchen** · Top city: **Pune**

## Files
- `data/` — star-schema tables (`orders`, `customers`, `products`) + flat file for quick import
- `src/dax_measures.txt` — every DAX measure used, ready to paste
- `src/build_guide.md` — step-by-step guide to build the .pbix in Power BI Desktop
- `images/dashboard_preview.png` — preview of the dashboard layout and numbers
