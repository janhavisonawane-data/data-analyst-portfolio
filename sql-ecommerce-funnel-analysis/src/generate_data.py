"""Generate synthetic e-commerce funnel events (labelled synthetic, seed=42)."""
import numpy as np, pandas as pd, os
rng=np.random.default_rng(42)
N=15000
devices=rng.choice(['Mobile','Desktop','Tablet'],N,p=[.62,.30,.08])
sources=rng.choice(['Organic','Paid Search','Social','Email','Direct'],N,p=[.30,.25,.20,.10,.15])
cats=rng.choice(['Electronics','Fashion','Home & Kitchen','Beauty','Sports'],N,p=[.28,.27,.20,.15,.10])
dates=pd.to_datetime('2025-01-01')+pd.to_timedelta(rng.integers(0,365,N),unit='D')
# base step probabilities, adjusted by device/source
p_cart=np.where(devices=='Desktop',.42,np.where(devices=='Mobile',.34,.30))
p_cart*=np.where(sources=='Email',1.25,np.where(sources=='Social',.80,1.0))
p_checkout=np.where(devices=='Desktop',.62,.52)
p_purchase=np.where(sources=='Email',.78,np.where(sources=='Paid Search',.70,.64))
cart=rng.random(N)<np.clip(p_cart,0,.95)
checkout=cart&(rng.random(N)<p_checkout)
purchase=checkout&(rng.random(N)<p_purchase)
price=np.round(rng.lognormal(7.6,.7,N),2)
rows=[]
steps=[('view_product',np.ones(N,bool)),('add_to_cart',cart),('begin_checkout',checkout),('purchase',purchase)]
for i in range(N):
    t=dates[i]+pd.Timedelta(hours=int(rng.integers(0,24)),minutes=int(rng.integers(0,60)))
    for j,(step,mask) in enumerate(steps):
        if mask[i]:
            rows.append(dict(event_id=len(rows)+1,session_id=f'S{i+1:05d}',user_id=f'U{rng.integers(1,9001):04d}',
                event_time=t+pd.Timedelta(minutes=int(j*rng.integers(1,20))),event_name=step,device=devices[i],
                traffic_source=sources[i],product_category=cats[i],
                order_value=price[i] if step=='purchase' else 0))
df=pd.DataFrame(rows)
out=os.path.join(os.path.dirname(__file__),'..','data','funnel_events.csv')
df.to_csv(out,index=False)
print(f"sessions={N} events={len(df)} purchases={purchase.sum()} conversion={purchase.mean():.2%}")
