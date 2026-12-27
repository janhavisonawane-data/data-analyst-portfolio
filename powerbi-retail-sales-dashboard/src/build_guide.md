# Build guide (Power BI Desktop, ~45 minutes)

1. **Get Data → Text/CSV** and import `orders.csv`, `customers.csv`, `products.csv` from `data/`.
2. In **Model view**, create relationships: `orders[customer_id] → customers[customer_id]` and `orders[product_id] → products[product_id]` (many-to-one, single direction).
3. Create a date table: Modeling → New Table → `Date = CALENDAR(DATE(2024,1,1), DATE(2025,12,31))`, add Year/Month columns, relate `orders[order_date] → Date[Date]`, and mark it as the date table.
4. Paste the measures from `dax_measures.txt` into the `orders` table (Modeling → New Measure, one at a time). Format revenue/profit as ₹, margins as %.
5. **Page 1 – Executive Overview:** KPI cards (Total Revenue, Total Profit, Total Orders, Average Order Value, Return Rate %), line chart Revenue by Month, bar chart Revenue by Category, bar chart Revenue by City, slicers for Year, Category, City.
6. **Page 2 – Product Performance:** table of Top 10 products by Revenue, Profit Margin % by Category, discount-band analysis.
7. **Page 3 – Customer Insights:** Revenue by Segment, Top 10 customers table, orders by segment.
8. **Page 4 – Returns & Payments:** Return Rate % by Category, donut chart of payment methods.
9. Theme: deep purple/magenta accents on white, consistent fonts, data labels on, gridlines off. Save as `Retail_Sales_Dashboard.pbix` and add a screenshot to `images/`.
