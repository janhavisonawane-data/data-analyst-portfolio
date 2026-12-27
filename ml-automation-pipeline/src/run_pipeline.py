"""Automated ML pipeline: generate -> clean -> feature engineering -> train -> evaluate -> predict -> report.
Single command: python src/run_pipeline.py
Synthetic data only."""
import numpy as np, pandas as pd, os, json, logging, datetime
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(f'{ROOT}/logs',exist_ok=True); os.makedirs(f'{ROOT}/results',exist_ok=True); os.makedirs(f'{ROOT}/data',exist_ok=True)
logging.basicConfig(filename=f'{ROOT}/logs/pipeline.log',level=logging.INFO,format='%(asctime)s %(levelname)s %(message)s')
log=logging.getLogger(__name__); rng=np.random.default_rng(7)
# 1 Generate dirty synthetic customer data
n=3000
df=pd.DataFrame({'customer_id':range(1,n+1),'age':rng.integers(18,70,n),'tenure_months':rng.integers(1,72,n),
 'monthly_spend':rng.lognormal(7.6,0.6,n).round(2),'support_tickets':rng.poisson(1.2,n),
 'late_payments':rng.poisson(0.7,n),'plan':rng.choice(['Basic','Premium','Enterprise'],n,p=[.5,.35,.15]),
 'city':rng.choice(['Mumbai','Pune','Delhi','Bengaluru'],n)})
logit=-2.0-0.04*df.tenure_months+0.35*df.support_tickets+0.55*df.late_payments-np.where(df.plan=='Premium',0.5,0)-np.where(df.plan=='Enterprise',0.9,0)
df['churned']=(rng.random(n)<1/(1+np.exp(-logit))).astype(int)
# inject dirt: missing, duplicates, outliers, inconsistent case
df.loc[rng.choice(n,60,replace=False),'monthly_spend']=np.nan
df.loc[rng.choice(n,30,replace=False),'age']=999
df=pd.concat([df,df.iloc[:25]],ignore_index=True); df.loc[0:20,'plan']=df.loc[0:20,'plan'].str.lower()
df.to_csv(f'{ROOT}/data/raw_customers.csv',index=False); log.info(f'Generated raw rows={len(df)}')
# 2 Clean
clean=df.drop_duplicates('customer_id').copy(); clean['plan']=clean.plan.str.title()
clean.loc[clean.age>100,'age']=np.nan; clean['age']=clean.age.fillna(clean.age.median())
clean['monthly_spend']=clean.monthly_spend.fillna(clean.monthly_spend.median())
clean.to_csv(f'{ROOT}/data/clean_customers.csv',index=False); log.info(f'Clean rows={len(clean)} churn_rate={clean.churned.mean():.4f}')
# 3 Features
X=pd.get_dummies(clean[['age','tenure_months','monthly_spend','support_tickets','late_payments','plan']],columns=['plan'],drop_first=True,dtype=float)
X['spend_per_tenure']=clean.monthly_spend/(clean.tenure_months+1); X['risk_score_raw']=clean.support_tickets+2*clean.late_payments
y=clean.churned.values; idx=rng.permutation(len(clean)); tr,te=idx[:2400],idx[2400:]
mu,sd=X.values[tr].mean(0),X.values[tr].std(0)+1e-9; Xtr=(X.values[tr]-mu)/sd; Xte=(X.values[te]-mu)/sd
# 4 Train logistic regression (gradient descent)
w=np.zeros(X.shape[1]); b=0.0
for epoch in range(800):
 p=1/(1+np.exp(-(Xtr@w+b))); g=Xtr.T@(p-y[tr])/len(tr)+0.01*w; gb=np.mean(p-y[tr]); w-=0.1*g; b-=0.1*gb
log.info('Model trained 800 epochs')
# 5 Evaluate
pte=1/(1+np.exp(-(Xte@w+b))); pred=(pte>=0.15).astype(int)
tp=int(((pred==1)&(y[te]==1)).sum()); fp=int(((pred==1)&(y[te]==0)).sum()); fn=int(((pred==0)&(y[te]==1)).sum()); tn=int(((pred==0)&(y[te]==0)).sum())
order=np.argsort(-pte); pos=y[te].sum(); neg=len(te)-pos; ranks=np.empty(len(te)); ranks[order]=np.arange(len(te),0,-1); auc=float((ranks[y[te]==1].sum()-pos*(pos+1)/2)/(pos*neg)) if pos and neg else 0
metrics={'rows_raw':int(len(df)),'rows_clean':int(len(clean)),'churn_rate_pct':round(float(clean.churned.mean()*100),2),
 'accuracy':round(float((tp+tn)/len(te)),3),'precision':round(tp/(tp+fp),3) if tp+fp else 0,'recall':round(tp/(tp+fn),3) if tp+fn else 0,
 'roc_auc':round(auc,3),'confusion_matrix':[[tn,fp],[fn,tp]],'test_rows':int(len(te))}
# 6 Predict all + report
pall=1/(1+np.exp(-(((X.values-mu)/sd)@w+b)))
out=clean[['customer_id','plan','city']].copy(); out['churn_probability']=pall.round(4)
out['risk_band']=pd.cut(pall,[0,.1,.25,1],labels=['Low','Medium','High']); out.to_csv(f'{ROOT}/results/predictions.csv',index=False)
metrics['high_risk_customers']=int((out.risk_band=='High').sum())
json.dump(metrics,open(f'{ROOT}/results/metrics.json','w'),indent=2)
report=f"""# Automated ML Pipeline Report\nGenerated: {datetime.datetime.now():%Y-%m-%d %H:%M}\n\n- Raw rows: {metrics['rows_raw']} -> clean rows: {metrics['rows_clean']}\n- Churn rate: {metrics['churn_rate_pct']}%\n- Accuracy: {metrics['accuracy']} | Precision: {metrics['precision']} | Recall: {metrics['recall']} | ROC-AUC: {metrics['roc_auc']}\n- High-risk customers flagged: {metrics['high_risk_customers']}\n\nPipeline steps automated: data generation/ingestion, cleaning (dedup, missing, outliers, case), feature engineering, train/test split, logistic regression training, evaluation, batch prediction, report + logs. Schedule with cron/Task Scheduler: `python src/run_pipeline.py`\n"""
open(f'{ROOT}/results/report.md','w').write(report); log.info(f'Done metrics={metrics}')
print(json.dumps(metrics,indent=2))
