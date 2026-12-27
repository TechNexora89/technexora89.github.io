from common import SAMPLES
from sales_report import run as sales
from api_sync import run as api
from ticket_triage import run as tickets
assert sales(SAMPLES/'sales.csv') == (3553,12,1)
assert api()==(7,1,0)
rows=tickets()
assert len(rows)==8 and sum(r[3]=='High' for r in rows)==3
print('All three offline demo projects passed verification.')
