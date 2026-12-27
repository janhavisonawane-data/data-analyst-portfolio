"""Build Excel KPI Tracker workbook (synthetic data) with formulas, conditional formatting, charts.
Sheets: README, Data (pivot-ready), KPI_Tracker (monthly target vs actual, SUMIFS), Dashboard (KPI cards + charts)."""
import numpy as np, pandas as pd, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule, DataBarRule
from openpyxl.chart import LineChart, BarChart, Reference
rng=np.random.default_rng(3); base=os.path.join(os.path.dirname(__file__),'..')
months=pd.period_range('2024-01','2025-12',freq='M')
cats=['Electronics','Fashion','Home & Kitchen','Beauty']
rows=[]
for m in months:
    season=1+.35*np.sin((m.month-10)/12*2*np.pi)
    for c in cats:
        orders=int(rng.normal(420,60)*season*(1.15 if c=='Electronics' else 1))
        aov=float(rng.normal({'Electronics':5200,'Fashion':1800,'Home & Kitchen':2400,'Beauty':1100}[c],150))
        rows.append(dict(month=str(m),category=c,orders=orders,revenue=round(orders*aov),returns=int(orders*rng.uniform(.02,.06)),
                         new_customers=int(orders*rng.uniform(.25,.4))))
df=pd.DataFrame(rows); df.to_csv(os.path.join(base,'data','monthly_sales.csv'),index=False)
wb=Workbook(); hdr=PatternFill('solid',fgColor='1F4E79'); hf=Font(color='FFFFFF',bold=True)
title=Font(size=16,bold=True,color='1F4E79'); thin=Border(*[Side(style='thin',color='B0B0B0')]*4)
def style_header(ws,row,n):
    for c in range(1,n+1):
        cell=ws.cell(row=row,column=c); cell.fill=hdr; cell.font=hf; cell.alignment=Alignment(horizontal='center')
# README
ws=wb.active; ws.title='README'; ws.sheet_properties.pageSetUpPr.fitToPage=True
for i,t in enumerate(['Excel KPI Tracker — synthetic data','Sheets: Data (pivot-ready) | KPI_Tracker (target vs actual) | Dashboard',
 'Skills: SUMIFS, IF, conditional formatting, data bars, native charts, KPI cards with formulas.',
 'Try it: Insert > PivotTable on Data; change targets in KPI_Tracker and watch variance/status update.'],1):
    ws.cell(row=i,column=1,value=t).font=title if i==1 else Font(size=11)
ws.column_dimensions['A'].width=110
# Data
ws=wb.create_sheet('Data'); ws.append(list(df.columns)); style_header(ws,1,len(df.columns))
for r in df.itertuples(index=False): ws.append(list(r))
ws.freeze_panes='A2'; ws.auto_filter.ref=f'A1:F{len(df)+1}'
for col,w in zip('ABCDEF',[12,18,10,14,10,16]): ws.column_dimensions[col].width=w
for r in range(2,len(df)+2): ws.cell(row=r,column=4).number_format='#,##0'
n=len(df)+1
# KPI tracker monthly totals via SUMIFS + targets
ws=wb.create_sheet('KPI_Tracker')
ws.append(['Month','Revenue Actual','Revenue Target','Variance %','Orders','Return Rate %','Status']); style_header(ws,1,7)
for i,m in enumerate(months):
    r=i+2; growth=1+i*.012
    ws.cell(row=r,column=1,value=str(m))
    ws.cell(row=r,column=2,value=f'=SUMIFS(Data!$D$2:$D${n},Data!$A$2:$A${n},$A{r})')
    ws.cell(row=r,column=3,value=round(4600000*growth))
    ws.cell(row=r,column=4,value=f'=IF($C{r}=0,0,$B{r}/$C{r}-1)')
    ws.cell(row=r,column=5,value=f'=SUMIFS(Data!$C$2:$C${n},Data!$A$2:$A${n},$A{r})')
    ws.cell(row=r,column=6,value=f'=SUMIFS(Data!$E$2:$E${n},Data!$A$2:$A${n},$A{r})/$E{r}')
    ws.cell(row=r,column=7,value=f'=IF($D{r}>=0,"On Track",IF($D{r}>=-0.1,"Watch","At Risk"))')
    for c in range(1,8): ws.cell(row=r,column=c).border=thin
    ws.cell(row=r,column=2).number_format='#,##0'; ws.cell(row=r,column=3).number_format='#,##0'
    ws.cell(row=r,column=4).number_format='0.0%'; ws.cell(row=r,column=6).number_format='0.0%'
last=len(months)+1
ws.conditional_formatting.add(f'D2:D{last}',CellIsRule(operator='lessThan',formula=['0'],fill=PatternFill('solid',fgColor='F8CBAD'),font=Font(color='9C0006')))
ws.conditional_formatting.add(f'D2:D{last}',CellIsRule(operator='greaterThanOrEqual',formula=['0'],fill=PatternFill('solid',fgColor='C6EFCE'),font=Font(color='006100')))
ws.conditional_formatting.add(f'B2:B{last}',DataBarRule(start_type='min',end_type='max',color='2E75B6'))
ws.conditional_formatting.add(f'F2:F{last}',ColorScaleRule(start_type='min',start_color='C6EFCE',end_type='max',end_color='FFC7CE'))
for col,w in zip('ABCDEFG',[12,16,16,12,10,14,12]): ws.column_dimensions[col].width=w
ws.freeze_panes='A2'
# Dashboard KPI cards (formulas) + charts
ws=wb.create_sheet('Dashboard'); ws['A1']='Sales KPI Dashboard (2024-2025, synthetic)'; ws['A1'].font=title
cards=[('Total Revenue',f'=SUM(Data!D2:D{n})','#,##0'),('Total Orders',f'=SUM(Data!C2:C{n})','#,##0'),
 ('Avg Order Value','=IF(B3=0,0,B2/B3)','#,##0'),('Return Rate %',f'=SUM(Data!E2:E{n})/SUM(Data!C2:C{n})','0.0%'),
 ('New Customers',f'=SUM(Data!F2:F{n})','#,##0'),('Months On Track',f'=COUNTIF(KPI_Tracker!G2:G{last},"On Track")','0')]
# place labels col A rows2.., values col B (fix AOV ref rows: revenue row2 orders row3)
for i,(label,formula,fmt) in enumerate(cards):
    r=i+2; ws.cell(row=r,column=1,value=label).font=Font(bold=True,color='FFFFFF')
    ws.cell(row=r,column=1).fill=PatternFill('solid',fgColor='2E75B6')
    c=ws.cell(row=r,column=2,value=formula); c.number_format=fmt; c.font=Font(size=13,bold=True)
ws.column_dimensions['A'].width=22; ws.column_dimensions['B'].width=20
line=LineChart(); line.title='Monthly Revenue vs Target'; line.y_axis.number_format='#,##0'
line.add_data(Reference(wb['KPI_Tracker'],min_col=2,max_col=3,min_row=1,max_row=last),titles_from_data=True)
line.set_categories(Reference(wb['KPI_Tracker'],min_col=1,min_row=2,max_row=last)); ws.add_chart(line,'D2')
bar=BarChart(); bar.title='Monthly Orders'
bar.add_data(Reference(wb['KPI_Tracker'],min_col=5,min_row=1,max_row=last),titles_from_data=True)
bar.set_categories(Reference(wb['KPI_Tracker'],min_col=1,min_row=2,max_row=last)); ws.add_chart(bar,'D18')
out=os.path.join(base,'Excel_KPI_Tracker.xlsx'); wb.save(out)
tot_rev=int(df.revenue.sum()); tot_ord=int(df.orders.sum())
monthly=df.groupby('month').revenue.sum(); targets=[round(4600000*(1+i*.012)) for i in range(len(months))]
on_track=sum(1 for v,t in zip(monthly,targets) if v>=t)
summary=f"Rows: {len(df)} (24 months x 4 categories)\nTotal revenue: Rs {tot_rev:,}\nTotal orders: {tot_ord:,}\nAOV: Rs {tot_rev/tot_ord:,.0f}\nReturn rate: {df.returns.sum()/tot_ord:.2%}\nMonths on track vs target: {on_track}/24\nBest month: {monthly.idxmax()} Rs {monthly.max():,}\nWorkbook: {out}"
open(os.path.join(base,'results','metrics.txt'),'w').write(summary); print(summary)
