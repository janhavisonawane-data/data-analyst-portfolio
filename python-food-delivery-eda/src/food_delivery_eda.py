"""EDA on synthetic food-delivery orders: KPIs, segment tables, charts."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, os
base=os.path.join(os.path.dirname(__file__),'..')
df=pd.read_csv(os.path.join(base,'data','food_delivery_orders.csv'),parse_dates=['order_time'])
d=df[df.status=='Delivered'].copy(); d['hour']=d.order_time.dt.hour; d['month']=d.order_time.dt.to_period('M').astype(str)
lines=[]
def log(s): lines.append(s); print(s)
log(f"Orders: {len(df):,} | Delivered: {len(d):,} | Cancelled: {(df.status=='Cancelled').mean():.2%}")
log(f"Revenue (delivered): Rs {d.final_amount.sum():,.0f} | AOV: Rs {d.final_amount.mean():,.0f} | Median AOV: Rs {d.final_amount.median():,.0f}")
log(f"Avg delivery: {d.delivery_mins.mean():.1f} mins | >45 mins: {(d.delivery_mins>45).mean():.1%} | Avg rating: {d.rating.mean():.2f}")
log(f"Peak hour: {d.hour.value_counts().idxmax()}:00 ({d.hour.value_counts().max():,} orders)")
for name,col in [('city','city'),('cuisine','cuisine'),('payment','payment'),('hour','hour'),('month','month')]:
    g=d.groupby(col).agg(orders=('order_id','count'),revenue=('final_amount','sum'),aov=('final_amount','mean'),
        avg_delivery=('delivery_mins','mean'),avg_rating=('rating','mean')).round(2).sort_values('revenue',ascending=False)
    g.to_csv(os.path.join(base,'results',f'by_{name}.csv')); log(f"\nBy {name}:\n{g.to_string()}")
disc=d.groupby('discount_pct').agg(orders=('order_id','count'),aov=('final_amount','mean'),revenue=('final_amount','sum')).round(1)
disc.to_csv(os.path.join(base,'results','by_discount.csv')); log(f"\nBy discount:\n{disc.to_string()}")
log(f"\nCorrelation delivery_mins vs rating: {d[['delivery_mins','rating']].corr().iloc[0,1]:.3f}")
# charts
fig,ax=plt.subplots(1,2,figsize=(11,4))
d.groupby('hour').size().plot(kind='bar',ax=ax[0],color='#e4572e'); ax[0].set_title('Orders by hour'); ax[0].set_ylabel('Orders')
d.groupby('cuisine').final_amount.sum().sort_values().plot(kind='barh',ax=ax[1],color='#2a9d8f'); ax[1].set_title('Revenue by cuisine (Rs)')
plt.tight_layout(); plt.savefig(os.path.join(base,'images','orders_hour_cuisine.png'),dpi=150); plt.close()
fig,ax=plt.subplots(1,2,figsize=(11,4))
ax[0].scatter(d.delivery_mins,d.rating,alpha=.15,s=8,color='#264653'); ax[0].set_xlabel('Delivery mins'); ax[0].set_ylabel('Rating'); ax[0].set_title('Slower delivery, lower rating')
d.groupby('city').final_amount.mean().sort_values().plot(kind='barh',ax=ax[1],color='#f4a261'); ax[1].set_title('AOV by city (Rs)')
plt.tight_layout(); plt.savefig(os.path.join(base,'images','delivery_rating_city_aov.png'),dpi=150); plt.close()
open(os.path.join(base,'results','metrics.txt'),'w').write('\n'.join(lines))
print("\nEDA done, charts saved")
