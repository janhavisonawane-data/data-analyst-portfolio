import sqlite3, pandas as pd, os
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
con=sqlite3.connect(':memory:')
con.executescript(open(f'{BASE}/src/schema.sql').read())
for t in ['customers','products','orders']:
    pd.read_csv(f'{BASE}/data/{t}.csv').to_sql(t,con,if_exists='append',index=False)
os.makedirs(f'{BASE}/results',exist_ok=True)
sql=open(f'{BASE}/src/analysis_queries.sql').read()
for block in sql.split(';'):
    lines=[l for l in block.strip().splitlines() if l.strip()]
    if not lines: continue
    name=lines[0].replace('--','').strip(); q='\n'.join(lines[1:])
    df=pd.read_sql(q,con); df.to_csv(f'{BASE}/results/{name}.csv',index=False)
    print(name, len(df), 'rows')
print('Done — results saved in results/')
