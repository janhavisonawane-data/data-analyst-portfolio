import pandas as pd
ai=pd.read_csv('data/monthly_category_sales.csv',parse_dates=['month'])
print(ai.groupby('category').revenue.sum().sort_values(ascending=False))
print(open('results/ai_insights.txt').read())
