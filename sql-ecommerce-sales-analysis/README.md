# SQL Project: E-commerce Sales Analysis

**Tools:** SQL, SQLite (queries also run in MySQL with minor date-function changes)  
**Data:** 6,000 orders · 800 customers · 25 products · Jan 2024–Dec 2025

## Business problem
An online retailer wants to know where revenue and profit come from, which customers matter most, and where returns and discounts are hurting margins.

## What I did
- Designed a normalised schema: `customers`, `products`, `orders` (`src/schema.sql`)
- Wrote 15 business queries (`src/analysis_queries.sql`) using JOINs, GROUP BY, CASE, CTEs, window functions (`RANK`, `LAG`, running totals) and subqueries
- Ran every query against the data (`src/run_queries.py`) and saved outputs to `results/`

## Key findings
- Delivered revenue **₹4.75 crore** with **₹1.53 crore** profit; average order value **₹8,422**
- **Home & Kitchen** is the top revenue category; **Pune** is the top city
- Return rate is **4.0%** of all orders — worth tracking by category
- Festive months (Oct–Nov) show the strongest sales, so inventory and offers should be planned ahead

## How to run
```bash
python src/run_queries.py
```
