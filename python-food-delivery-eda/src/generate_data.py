"""Generate synthetic food-delivery orders (labelled synthetic, seed=7)."""
import numpy as np, pandas as pd, os
rng=np.random.default_rng(7); N=10000
cities=rng.choice(['Mumbai','Pune','Delhi','Bengaluru','Hyderabad'],N,p=[.32,.20,.20,.18,.10])
cuisines=rng.choice(['North Indian','South Indian','Chinese','Pizza','Biryani','Fast Food','Desserts'],N,p=[.24,.16,.15,.14,.15,.10,.06])
hour=rng.choice(np.arange(8,24),N,p=np.array([2,2,3,5,9,10,7,4,3,4,6,9,12,11,7,5])/99)
dates=pd.to_datetime('2025-01-01')+pd.to_timedelta(rng.integers(0,365,N),unit='D')+pd.to_timedelta(hour,unit='h')
base={'North Indian':420,'South Indian':280,'Chinese':360,'Pizza':550,'Biryani':380,'Fast Food':300,'Desserts':260}
amount=np.array([base[c] for c in cuisines])*rng.lognormal(0,.35,N)
discount=rng.choice([0,10,20,30,40],N,p=[.35,.25,.22,.12,.06])
final=np.round(amount*(1-discount/100),2)
peak=np.isin(hour,[12,13,19,20,21])
delivery=np.round(np.clip(rng.normal(34,9,N)+peak*8+(cities=='Mumbai')*4,12,95),0)
rating=np.round(np.clip(4.6-(delivery-30)*.018+rng.normal(0,.45,N),1,5),1)
cancelled=rng.random(N)<(.03+(delivery>60)*.06)
df=pd.DataFrame(dict(order_id=[f'FD{i+1:05d}' for i in range(N)],order_time=dates,city=cities,cuisine=cuisines,
 restaurant=[f'Restaurant {i}' for i in rng.integers(1,251,N)],order_amount=np.round(amount,2),discount_pct=discount,
 final_amount=final,payment=rng.choice(['UPI','Card','Cash','Wallet'],N,p=[.55,.22,.13,.10]),
 delivery_mins=delivery,rating=np.where(cancelled,np.nan,rating),status=np.where(cancelled,'Cancelled','Delivered')))
out=os.path.join(os.path.dirname(__file__),'..','data','food_delivery_orders.csv')
df.to_csv(out,index=False); print(df.shape, df.status.value_counts().to_dict())
