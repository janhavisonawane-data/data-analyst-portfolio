"""Customer churn EDA + Logistic Regression.
Uses scikit-learn when available; falls back to a NumPy implementation."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt, os
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df=pd.read_csv(f'{BASE}/data/customer_churn.csv')
os.makedirs(f'{BASE}/images',exist_ok=True); os.makedirs(f'{BASE}/results',exist_ok=True)
print('Churn rate by segment (%):\n',df.groupby('segment').churned.mean().mul(100).round(2))
print('\nChurn rate by city (%):\n',df.groupby('city').churned.mean().mul(100).round(2).sort_values(ascending=False))
df.groupby('segment').churned.mean().mul(100).plot(kind='bar',color='#7b2d8b',title='Churn rate by segment (%)',ylabel='% churned')
plt.tight_layout(); plt.savefig(f'{BASE}/images/churn_by_segment.png',dpi=150); plt.close()
df.boxplot(column='days_since_last_order',by='churned'); plt.title('Days since last order: retained (0) vs churned (1)'); plt.suptitle('')
plt.tight_layout(); plt.savefig(f'{BASE}/images/recency_vs_churn.png',dpi=150); plt.close()
X=df[['age','tenure_days','order_count','total_spend','days_since_last_order','returns']]
X=pd.get_dummies(pd.concat([X,df[['segment','city']]],axis=1),drop_first=True).astype(float)
y=df.churned.values
rng=np.random.default_rng(42); idx=rng.permutation(len(df)); cut=int(.75*len(df)); tr,te=idx[:cut],idx[cut:]
mu,sd=X.values[tr].mean(0),X.values[tr].std(0)+1e-9
Xtr=(X.values[tr]-mu)/sd; Xte=(X.values[te]-mu)/sd; ytr,yte=y[tr],y[te]
try:
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_auc_score
    m=LogisticRegression(max_iter=1000,class_weight='balanced').fit(Xtr,ytr)
    prob=m.predict_proba(Xte)[:,1]; coef=m.coef_[0]; engine='scikit-learn'
except ImportError:
    w=np.zeros(X.shape[1]); b=0.0; pos=(ytr==0).sum()/max((ytr==1).sum(),1)
    sw=np.where(ytr==1,pos,1.0)
    for _ in range(3000):
        p=1/(1+np.exp(-(Xtr@w+b))); g=Xtr.T@(sw*(p-ytr))/len(ytr)+0.01*w; gb=np.sum(sw*(p-ytr))/len(ytr)
        w-=0.1*g; b-=0.1*gb
    prob=1/(1+np.exp(-(Xte@w+b))); coef=w; engine='NumPy logistic regression'
pred=(prob>=0.5).astype(int)
tp=int(((pred==1)&(yte==1)).sum()); fp=int(((pred==1)&(yte==0)).sum()); fn=int(((pred==0)&(yte==1)).sum()); tn=int(((pred==0)&(yte==0)).sum())
order=np.argsort(prob); ranks=np.empty(len(prob)); ranks[order]=np.arange(1,len(prob)+1)
auc=(ranks[yte==1].sum()- (yte==1).sum()*((yte==1).sum()+1)/2)/((yte==1).sum()*(yte==0).sum())
metrics=(f"Engine: {engine}\nAccuracy: {(tp+tn)/len(yte):.3f}\nPrecision: {tp/max(tp+fp,1):.3f}\n"
         f"Recall: {tp/max(tp+fn,1):.3f}\nROC-AUC: {auc:.3f}\nConfusion matrix [[TN,FP],[FN,TP]]: [[{tn},{fp}],[{fn},{tp}]]\n")
print(metrics); open(f'{BASE}/results/metrics.txt','w').write(metrics)
pd.Series(coef,index=X.columns).sort_values(key=abs,ascending=False).head(10).plot(kind='barh',color='#c2185b',title='Top churn drivers (model coefficients)')
plt.tight_layout(); plt.savefig(f'{BASE}/images/churn_drivers.png',dpi=150); plt.close()
