"""Independent Python ETL engine and reproducible command-line runner."""
import argparse, csv, json, math, re
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
ORDER_FIELDS=["order_id","sku","qty","unit_price","email","region"]
CAT_FIELDS=["sku","product","category","standard_price"]
DEFAULT=dict(minQty=1,maxQty=100,priceTolerance=20,requireEmail=True,dedupe=True,strictPrice=True,normalize=True,region="ALL")
def money(n):return float(Decimal(str(n)).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP))
def finite(v):
    try:
        x=float(v)
        return x if math.isfinite(x) else None
    except (ValueError,TypeError,OverflowError):return None
def validate_config(c):
    x={**DEFAULT,**c}
    for k in ("minQty","maxQty","priceTolerance"):
        v=finite(x[k])
        if v is None:raise ValueError("Invalid numeric rule")
        x[k]=v
    if x["minQty"]%1 or x["maxQty"]%1 or not 1<=x["minQty"]<=x["maxQty"]<=100000 or not 0<=x["priceTolerance"]<=1000:raise ValueError("Invalid rule range")
    if x["region"] not in ("ALL","EU","NA","APAC"):raise ValueError("Invalid region")
    for k in ("requireEmail","dedupe","strictPrice","normalize"):
        if not isinstance(x[k],bool):raise ValueError("Rule must be boolean")
    return x
def validate_source(kind,rows):
    fields=ORDER_FIELDS if kind=="orders" else CAT_FIELDS
    if not isinstance(rows,list) or not 1<=len(rows)<=10000:raise ValueError("Import 1–10,000 rows")
    if any(not isinstance(r,dict) or any(k not in r for k in fields) for r in rows):raise ValueError("Missing required columns")
    clean=[{k:str(r[k] if r[k] is not None else "") for k in fields} for r in rows]
    if kind=="catalog":
        seen=set()
        for r in clean:
            k=r["sku"].strip().upper();p=finite(r["standard_price"])
            if not k or k in seen or not r["product"].strip() or not r["category"].strip() or p is None or p<=0:raise ValueError("Invalid catalog record")
            seen.add(k)
    return clean
def run(s,cfg=None):
    c=validate_config(cfg or {}); orders=validate_source("orders",s["orders"]); catalog=validate_source("catalog",s["catalog"]); lookup={p["sku"].strip().upper():p for p in catalog}
    seen=set(); clean=[]; rejected=[]; skipped=[]; reasons={}; categories={}; normalized=joined=0
    for i,raw in enumerate(orders,1):
        r=dict(raw); issues=[]
        if c["normalize"]:
            r={k:v.strip() for k,v in r.items()}
            for k in ("sku","order_id","region"):r[k]=r[k].upper()
            r["email"]=r["email"].lower()
            if r!=raw: normalized+=1
        if c["region"]!="ALL" and r["region"]!=c["region"]:
            skipped.append(dict(row=i,**r,reason="Region filtered"));continue
        p=lookup.get(r["sku"])
        if p: joined+=1
        q=finite(r["qty"]);price=finite(r["unit_price"])
        if not r["order_id"].strip():issues.append("Missing order ID")
        elif c["dedupe"] and r["order_id"] in seen:issues.append("Duplicate order ID")
        if r["order_id"].strip():seen.add(r["order_id"])
        if not p:issues.append("Unknown SKU")
        if q is None or q%1 or q<c["minQty"] or q>c["maxQty"]:issues.append("Quantity outside rule")
        if price is None or price<=0:issues.append("Invalid unit price")
        elif p and c["strictPrice"] and abs(price-float(p["standard_price"]))/float(p["standard_price"])*100>c["priceTolerance"]+1e-8:issues.append("Price variance")
        if c["requireEmail"] and not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+",r["email"]):issues.append("Invalid email")
        if r["region"] not in ("EU","NA","APAC"):issues.append("Invalid region")
        if issues:
            for x in issues:reasons[x]=reasons.get(x,0)+1
            rejected.append(dict(row=i,**r,reason="; ".join(issues)))
        else:
            row={**r,"qty":int(q),"unit_price":money(price),"product":p["product"],"category":p["category"],"standard_price":money(float(p["standard_price"])),"net_amount":money(q*price)}
            clean.append(row);categories[p["category"]]=money(categories.get(p["category"],0)+row["net_amount"])
    total=money(sum(r["net_amount"] for r in clean));eligible=len(orders)-len(skipped)
    stats=dict(input=len(orders),catalog=len(catalog),normalized=normalized,joined=joined,accepted=len(clean),rejected=len(rejected),skipped=len(skipped),total=total,quality=money(len(clean)/eligible*100) if eligible else 0)
    return dict(clean=clean,rejected=rejected,skipped=skipped,reasons=reasons,categories=categories,stats=stats)
def read_csv(path):
    with open(path,encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        if not reader.fieldnames or len(set(reader.fieldnames))!=len(reader.fieldnames):raise ValueError("Missing or duplicate CSV headers")
        rows=list(reader)
        if any(None in r or any(v is None for v in r.values()) for r in rows):raise ValueError("Invalid CSV column count")
        return rows
def write_csv(path,rows,fields):
    with open(path,"w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for row in rows:
            w.writerow({k:("'"+v if isinstance(v,str) and re.match(r"^\s*[=+@-]",v) else v) for k,v in row.items()})
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--orders",required=True);p.add_argument("--catalog",required=True);p.add_argument("--config");p.add_argument("--out",default="output")
    a=p.parse_args();c=json.loads(Path(a.config).read_text()) if a.config else DEFAULT;r=run({"orders":read_csv(a.orders),"catalog":read_csv(a.catalog)},c);out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    write_csv(out/"clean.csv",r["clean"],ORDER_FIELDS+["product","category","standard_price","net_amount"])
    for key in ("rejected","skipped"):write_csv(out/(key+".csv"),r[key],["row"]+ORDER_FIELDS+["reason"])
    (out/"manifest.json").write_text(json.dumps({"config":c,"stats":r["stats"],"reasons":r["reasons"],"categories":r["categories"]},indent=2))
    print(json.dumps(r["stats"],indent=2))
