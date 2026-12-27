"""Return source cards for a rule or a specific ID. No network."""
import argparse,json
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('key')
p.add_argument('--term',default='')
p.add_argument('--limit',type=int,default=5)
p.add_argument('--offset',type=int,default=0)
a=p.parse_args()
if not 1<=a.limit<=50 or a.offset<0:p.error('limit 1..50, offset >= 0')
with (Path(__file__).resolve().parents[1]/'references/cards.jsonl').open() as f:
 rows=[json.loads(line) for line in f]
matches=[r for r in rows if a.key.casefold() in [k.casefold() for k in [r['id'],*r['rules']]] and a.term.casefold() in ' '.join(str(r[k]) for k in ('symptom','alternative','scope','model','check')).casefold()]
print(json.dumps(dict(total=len(matches),cards=matches[a.offset:a.offset+a.limit]),ensure_ascii=False,indent=2))
