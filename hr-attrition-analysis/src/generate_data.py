"""Generate synthetic HR employee data (labelled synthetic, seed=11)."""
import numpy as np, pandas as pd, os
rng=np.random.default_rng(11); N=1800
dept=rng.choice(['Sales','Engineering','Operations','HR','Finance'],N,p=[.28,.34,.20,.08,.10])
roles={'Sales':'Sales Executive','Engineering':'Software Engineer','Operations':'Operations Analyst','HR':'HR Executive','Finance':'Finance Analyst'}
age=np.clip(rng.normal(34,8,N),21,60).round().astype(int)
tenure=np.clip(rng.gamma(2.2,1.8,N),0,20).round(1)
salary=np.round((28000+ (dept=='Engineering')*22000+(dept=='Finance')*12000+tenure*1800+rng.normal(0,7000,N))/500)*500
overtime=rng.random(N)<.28
satisfaction=rng.integers(1,6,N); wlb=rng.integers(1,6,N)
distance=np.clip(rng.gamma(2,6,N),1,45).round(0)
logit=-2.1+overtime*1.15+(3-satisfaction)*.42+(3-wlb)*.30+np.maximum(0,45000-salary)/30000+distance*.018-tenure*.07
p=1/(1+np.exp(-logit)); attrition=(rng.random(N)<p).astype(int)
df=pd.DataFrame(dict(employee_id=[f'E{i+1:04d}' for i in range(N)],age=age,gender=rng.choice(['Female','Male'],N,p=[.46,.54]),
 department=dept,job_role=[roles[d] for d in dept],monthly_salary=salary,years_at_company=tenure,
 overtime=np.where(overtime,'Yes','No'),job_satisfaction=satisfaction,work_life_balance=wlb,
 distance_km=distance,attrition=np.where(attrition,'Yes','No')))
out=os.path.join(os.path.dirname(__file__),'..','data','hr_employees.csv')
df.to_csv(out,index=False); print(df.shape,'attrition',f"{attrition.mean():.2%}")
