"""Load synthetic funnel CSV into SQLite, run all queries, save results/*.csv"""
import sqlite3, pandas as pd, os, re
base=os.path.join(os.path.dirname(__file__),'..')
df=pd.read_csv(os.path.join(base,'data','funnel_events.csv'))
con=sqlite3.connect(':memory:')
con.executescript(open(os.path.join(base,'src','schema.sql')).read())
df.to_sql('funnel_events',con,if_exists='append',index=False)
sql=open(os.path.join(base,'src','analysis_queries.sql')).read()
queries=[q.strip() for q in sql.split(';') if 'SELECT' in q.upper() or 'WITH' in q.upper()]
for i,q in enumerate(queries,1):
    q=re.sub(r'--.*','',q).strip()
    r=pd.read_sql(q,con)
    r.to_csv(os.path.join(base,'results',f'{i:02d}_result.csv'),index=False)
    print(f"\n--- Query {i} ---\n{r.to_string(index=False)}")
print(f"\nRan {len(queries)} queries OK")
