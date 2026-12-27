"""Optional loopback-only Python verification API with SQLite run summaries."""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from datetime import datetime,timezone
import json, sqlite3, time, uuid
from relay import run
ROOT=Path(__file__).resolve().parent
DB=ROOT/"relay_runs.sqlite3"
def init():
    with sqlite3.connect(DB) as con:con.execute("CREATE TABLE IF NOT EXISTS runs (id TEXT PRIMARY KEY, created TEXT NOT NULL, duration REAL NOT NULL, stats TEXT NOT NULL, config TEXT NOT NULL)")
def record(result,config,duration):
    ident=str(uuid.uuid4());created=datetime.now(timezone.utc).isoformat()
    with sqlite3.connect(DB) as con:con.execute("INSERT INTO runs VALUES (?,?,?,?,?)",(ident,created,duration,json.dumps(result["stats"]),json.dumps(config)))
    return ident
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**k):super().__init__(*a,directory=str(ROOT),**k)
    def do_GET(self):
        if self.path=="/api/runs":
            with sqlite3.connect(DB) as con:rows=con.execute("SELECT * FROM runs ORDER BY created DESC LIMIT 100").fetchall()
            self.respond(200,{"runs":[dict(id=r[0],created=r[1],duration_ms=r[2],stats=json.loads(r[3]),config=json.loads(r[4])) for r in rows]});return
        if self.path.split("?")[0].endswith((".sqlite3",".sqlite3-wal",".sqlite3-shm")):self.send_error(404);return
        super().do_GET()
    def do_POST(self):
        if self.path!="/api/verify":self.send_error(404);return
        try:
            n=int(self.headers.get("Content-Length",0))
            if not 0<n<=6_000_000:raise ValueError("Invalid body size")
            data=json.loads(self.rfile.read(n));started=time.perf_counter();r=run(data["data"],data["config"]);duration=(time.perf_counter()-started)*1000;ident=record(r,data["config"],duration)
            self.respond(200,{"result":r,"run_id":ident,"duration_ms":duration})
        except (ValueError,TypeError,KeyError,OverflowError) as exc:self.respond(400,{"error":str(exc)})
    def respond(self,code,obj):
        payload=json.dumps(obj,allow_nan=False).encode();self.send_response(code);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(payload)));self.end_headers();self.wfile.write(payload)
if __name__=="__main__":
    init();print("NexoraRelay local API at http://127.0.0.1:8766",flush=True);ThreadingHTTPServer(("127.0.0.1",8766),Handler).serve_forever()
