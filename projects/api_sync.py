"""Fetch JSON from an authorized HTTP endpoint or bundled fixture; normalize, deduplicate, export."""
import argparse,csv,json
from urllib.request import urlopen,Request
from common import SAMPLES,OUT,report,table
def run(source=None):
    if source:
        with urlopen(Request(source,headers={'Accept':'application/json'}),timeout=15) as r:
            raw=json.load(r)
    else:
        raw=json.loads((SAMPLES/'inventory.json').read_text())
    if not isinstance(raw,list): raise ValueError('Expected a JSON array of inventory records')
    normalized={}; rejected=duplicates=0
    for x in raw:
        try:
            sku=str(x['sku']).strip(); name=str(x['name']).strip(); quantity=int(x['quantity'])
            if not sku or not name or quantity<0: raise ValueError()
            if sku in normalized: duplicates+=1
            normalized[sku]=(sku,name,quantity,'Low stock' if quantity<5 else 'In stock')
        except (KeyError,TypeError,ValueError): rejected+=1
    rows=list(normalized.values())
    with open(OUT/'inventory.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['sku','name','quantity','status']);w.writerows(rows)
    report('api_report.html','API-to-CSV inventory sync','Normalize structured JSON, deduplicate by SKU and identify low-stock items.',[('Unique records',len(rows)),('Duplicates merged',duplicates),('Low-stock alerts',sum(r[2]<5 for r in rows))],'<section class="panel"><h2>Normalized inventory</h2>'+table(['SKU','Product','Quantity','Status'],rows)+'</section>',f'Python • JSON • CSV • HTTP | {"Live endpoint" if source else "Bundled synthetic API fixture (offline)"}; {rejected} rejected records.')
    return len(rows),duplicates,rejected
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--url',help='Authorized endpoint returning the sample JSON schema'); print(run(p.parse_args().url))
