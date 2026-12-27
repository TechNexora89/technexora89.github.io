"""Optional local Python verification server. No login, no network deployment."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from decimal import Decimal
import json, math
from reconcile import match, SCHEMAS
ROOT=Path(__file__).resolve().parent
def verified_data(body):
    data=body["data"]; result={}
    for kind,schema in SCHEMAS.items():
        rows=data[kind]
        if not isinstance(rows,list) or not 0<len(rows)<=10000: raise ValueError("Invalid row count")
        seen=set(); cleaned=[]
        for row in rows:
            item={}
            for key in schema:
                val=row[key]
                if key in ("qty","unit"):
                    val=Decimal(str(val))
                    if not val.is_finite() or val<0 or (key=="qty" and (val<=0 or val!=val.to_integral_value())):raise ValueError("Invalid numeric field")
                elif not isinstance(val,str) or not val.strip():raise ValueError("Missing text field")
                item[key]=val
            if item["id"] in seen:raise ValueError("Duplicate ID")
            seen.add(item["id"]);cleaned.append(item)
        result[kind]=cleaned
    tol=Decimal(str(body["tolerance"]))
    if not tol.is_finite() or not 0<=tol<=100:raise ValueError("Invalid tolerance")
    return match(*(result[k] for k in SCHEMAS),tol)
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
    def do_POST(self):
        if self.path!="/api/verify":self.send_error(404);return
        try:
            size=int(self.headers.get("Content-Length",0))
            if not 0<size<=6_000_000:raise ValueError("Invalid body size")
            payload=verified_data(json.loads(self.rfile.read(size)))
            self.respond(200,{"rows":payload})
        except (ValueError,KeyError,TypeError,ArithmeticError) as e:self.respond(400,{"error":str(e)})
    def respond(self,code,obj):
        raw=json.dumps(obj,default=str).encode();self.send_response(code);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(raw)));self.end_headers();self.wfile.write(raw)
if __name__=="__main__":
    print("NexoraProof: http://127.0.0.1:8765",flush=True)
    ThreadingHTTPServer(("127.0.0.1",8765),Handler).serve_forever()
