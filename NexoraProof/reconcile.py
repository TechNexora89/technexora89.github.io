"""Independent Python CLI for the same procurement reconciliation rules.
Usage: python reconcile.py --orders samples/orders.csv --receipts samples/receipts.csv --invoices samples/invoices.csv --output review.csv
"""
import argparse, csv, math
from decimal import Decimal, ROUND_HALF_UP
SCHEMAS={"orders":("id","vendor","item","qty","unit"),"receipts":("id","po","qty"),"invoices":("id","po","vendor","qty","unit","date")}
def load(path,kind):
    with open(path,encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    if not rows: raise ValueError(f"{kind}: empty file")
    seen=set()
    for i,row in enumerate(rows,2):
        for k in SCHEMAS[kind]:
            if not row.get(k,"").strip(): raise ValueError(f"{kind} row {i}: missing {k}")
            row[k]=row[k].strip()
        if row["id"] in seen: raise ValueError(f"duplicate id {row['id']}")
        seen.add(row["id"])
        for k in ("qty","unit"):
            if k in SCHEMAS[kind]:
                v=Decimal(row[k])
                if not v.is_finite() or v<0 or (k=="qty" and (v<=0 or v!=v.to_integral_value())): raise ValueError(f"invalid {k}")
                row[k]=v
    return rows
def cents(n):return n.quantize(Decimal(".01"),rounding=ROUND_HALF_UP)
def match(orders,receipts,invoices,tolerance=Decimal(0)):
    order_map={o["id"]:o for o in orders}; seen=set(); output=[]
    for inv in invoices:
        po=order_map.get(inv["po"]); gr=[r for r in receipts if r["po"]==inv["po"]]; received=sum((r["qty"] for r in gr),Decimal(0)); total=cents(inv["qty"]*inv["unit"]); issues=[]
        def flag(code,severity,amount):issues.append((code,severity,amount))
        print_id=(inv["po"],inv["vendor"].lower(),inv["qty"],inv["unit"])
        if print_id in seen:flag("DUPLICATE","high",total)
        seen.add(print_id)
        if not po:flag("NO_PO","high",total)
        else:
            if po["vendor"].lower()!=inv["vendor"].lower():flag("VENDOR","high",total)
            if not gr:flag("NO_RECEIPT","high",total)
            elif inv["qty"]>received:flag("RECEIPT_QTY","high",(inv["qty"]-received)*inv["unit"])
            if inv["qty"]!=po["qty"]:flag("PO_QTY","high" if inv["qty"]>po["qty"] else "medium",max(0,inv["qty"]-po["qty"])*inv["unit"])
            if abs(inv["unit"]-po["unit"])>po["unit"]*tolerance/100+Decimal("0.00000001"):flag("PRICE","medium",max(0,inv["unit"]-po["unit"])*inv["qty"])
        output.append(dict(invoice=inv["id"],po=inv["po"],vendor=inv["vendor"],total=total,exposure=cents(min(total,max([Decimal(0)]+[x[2] for x in issues]))),match_status="High risk" if any(x[1]=="high" for x in issues) else "Review" if issues else "Matched",exceptions=";".join(x[0] for x in issues)))
    return output
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in SCHEMAS:p.add_argument("--"+k,required=True)
    p.add_argument("--tolerance",type=Decimal,default=Decimal(0));p.add_argument("--output",default="review.csv");args=p.parse_args()
    if not args.tolerance.is_finite() or not 0<=args.tolerance<=100:p.error("tolerance must be 0–100")
    out=match(*(load(getattr(args,k),k) for k in SCHEMAS),args.tolerance)
    with open(args.output,"w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
    print(f"Reconciled {len(out)} invoices; {sum(r['match_status']!='Matched' for r in out)} require review.")
