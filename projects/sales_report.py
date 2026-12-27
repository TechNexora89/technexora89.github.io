"""Validate sales CSV and generate grouped summary CSV and HTML dashboard."""
import csv, argparse
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from common import SAMPLES, OUT, report, table, bars
def run(source):
    totals=defaultdict(Decimal); count=0; rejects=[]
    with open(source,newline='',encoding='utf-8-sig') as f:
        for i,row in enumerate(csv.DictReader(f),2):
            try:
                category=row['category'].strip()
                units=int(row['units']); price=Decimal(row['unit_price'])
                if not category or units<=0 or not price.is_finite() or price<0: raise ValueError('invalid category, units or price')
                totals[category]+=units*price; count+=1
            except (ValueError,KeyError,InvalidOperation,TypeError) as ex: rejects.append((i,str(ex)))
    data=sorted(totals.items(),key=lambda x:-x[1])
    total=sum(totals.values(),Decimal(0)); money=lambda x:f"${x:,.2f}"
    with open(OUT/'sales_summary.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['category','revenue_usd']); w.writerows((k,f'{v:.2f}') for k,v in data)
    with open(OUT/'sales_rejected.csv','w',newline='') as f:
        w=csv.writer(f); w.writerow(['row','reason']); w.writerows(rejects)
    content='<div class="grid"><section class="panel"><h2>Revenue by category</h2>'+bars(data,money)+'</section><section class="panel"><h2>Export preview</h2>'+table(['Category','Revenue'],[(k,money(v)) for k,v in data])+'</section></div>'
    report('sales_report.html','Sales reporting automation','Convert sales records into validated, Excel-compatible summaries and a visual report.',[('Total revenue',money(total)),('Valid rows',count),('Rejected rows',len(rejects))],content,'Python • CSV • Decimal arithmetic | Synthetic example data; no client data.')
    return total,count,len(rejects)
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--input',default=SAMPLES/'sales.csv'); print(run(a.parse_args().input))
