"""HR attrition EDA + logistic regression (NumPy) on synthetic data."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt, os
base=os.path.join(os.path.dirname(__file__),'..')
df=pd.read_csv(os.path.join(base,'data','hr_employees.csv')); df['left']=(df.attrition=='Yes').astype(int)
lines=[]
def log(s): lines.append(s); print(s)
log(f"Employees: {len(df):,} | Attrition: {df.left.mean():.2%} ({df.left.sum()} left)")
for col in ['department','overtime','job_satisfaction','gender']:
    g=df.groupby(col).agg(employees=('employee_id','count'),attrition_rate=('left','mean'),avg_salary=('monthly_salary','mean')).round(3)
    g.to_csv(os.path.join(base,'results',f'attrition_by_{col}.csv')); log(f"\nBy {col}:\n{g.to_string()}")
df['tenure_band']=pd.cut(df.years_at_company,[-1,1,3,5,10,25],labels=['<1y','1-3y','3-5y','5-10y','10y+'])
g=df.groupby('tenure_band',observed=True).agg(employees=('employee_id','count'),attrition_rate=('left','mean')).round(3)
g.to_csv(os.path.join(base,'results','attrition_by_tenure.csv')); log(f"\nBy tenure:\n{g.to_string()}")
log(f"\nAvg salary left vs stayed: Rs {df[df.left==1].monthly_salary.mean():,.0f} vs Rs {df[df.left==0].monthly_salary.mean():,.0f}")
# logistic regression, numpy gradient descent, 80/20 split
X=pd.get_dummies(df[['age','monthly_salary','years_at_company','job_satisfaction','work_life_balance','distance_km','overtime','department']],columns=['overtime','department'],drop_first=True).astype(float)
y=df.left.values.astype(float); rng=np.random.default_rng(0); idx=rng.permutation(len(df)); tr,te=idx[:1440],idx[1440:]
mu,sd=X.values[tr].mean(0),X.values[tr].std(0)+1e-9
Xtr=np.c_[np.ones(len(tr)),(X.values[tr]-mu)/sd]; Xte=np.c_[np.ones(len(te)),(X.values[te]-mu)/sd]
w=np.zeros(Xtr.shape[1])
for _ in range(2000):
    p=1/(1+np.exp(-Xtr@w)); w-=0.1*(Xtr.T@(p-y[tr])/len(tr)+0.001*np.r_[0,w[1:]])
p=1/(1+np.exp(-Xte@w)); pred=(p>=.5).astype(int); yt=y[te]
acc=(pred==yt).mean(); tp=((pred==1)&(yt==1)).sum(); fp=((pred==1)&(yt==0)).sum(); fn=((pred==0)&(yt==1)).sum()
prec=tp/max(tp+fp,1); rec=tp/max(tp+fn,1)
order=np.argsort(p); ranks=np.empty(len(p)); ranks[order]=np.arange(1,len(p)+1)
auc=(ranks[yt==1].sum()-yt.sum()*(yt.sum()+1)/2)/(yt.sum()*(len(yt)-yt.sum()))
log(f"\nLogistic regression test: accuracy={acc:.3f} precision={prec:.3f} recall={rec:.3f} ROC-AUC={auc:.3f}")
coef=pd.Series(w[1:],index=X.columns).sort_values(key=abs,ascending=False)
coef.round(3).to_csv(os.path.join(base,'results','model_coefficients.csv')); log(f"Top drivers:\n{coef.head(6).round(3).to_string()}")
fig,ax=plt.subplots(1,2,figsize=(11,4))
(df.groupby('department').left.mean()*100).sort_values().plot(kind='barh',ax=ax[0],color='#c0392b'); ax[0].set_title('Attrition % by department'); ax[0].set_xlabel('%')
(df.groupby('overtime').left.mean()*100).plot(kind='bar',ax=ax[1],color='#2471a3'); ax[1].set_title('Attrition % by overtime'); ax[1].set_ylabel('%')
plt.tight_layout(); plt.savefig(os.path.join(base,'images','attrition_department_overtime.png'),dpi=150); plt.close()
open(os.path.join(base,'results','metrics.txt'),'w').write('\n'.join(lines)); print("\nHR analysis done")
