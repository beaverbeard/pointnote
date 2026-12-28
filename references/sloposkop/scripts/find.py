"""Offline cross-index. Keep cards, field evidence and audit interpretations distinct."""
import argparse,json
from pathlib import Path
from itertools import chain
ref=Path(__file__).resolve().parents[1]/'references'
def records(name):
    with (ref/(name+'.jsonl')).open(encoding='utf-8') as f:
        for line in f: yield json.loads(line)
def norm(s): return str(s).casefold().replace('ё','е')
def query(a):
    mechanisms={t['id']:t for t in records('mechanisms')}
    key=norm(a.key)
    for row in chain(records('cards'),records('observations')):
        field='observation' if 'mechanism' in row else 'card'
        if a.base not in ('all',field):continue
        matched=[row['id'],*row['rules']]
        if field=='observation':
            matched.extend([row['source'],row['mechanism']])
            if a.role and a.role!=row['role']:continue
            if norm(a.medium) not in norm(row['medium']):continue
            if a.kind and a.kind!=row['kind']:continue
        elif a.medium or a.kind or a.role:continue
        if key!='*' and key not in map(norm,matched):continue
        meta=mechanisms.get(row.get('mechanism'))
        haystack=norm(' '.join(str(v) for v in row.values()))
        if not all(norm(s) in haystack for s in a.term):continue
        yield dict(base=field,record=row,audit=meta)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('key',nargs='?',default='*',help='rule, mechanism, work or record ID')
    p.add_argument('--base',choices=['all','card','observation'],default='all')
    p.add_argument('--term',action='append',default=[])
    p.add_argument('--role',choices=['support','limit','context'])
    p.add_argument('--medium',default='',help='substring of the original field label')
    p.add_argument('--kind',choices=['reaction','practice','perception','measurement','process','counter'])
    p.add_argument('--limit',type=int,default=4)
    p.add_argument('--offset',type=int,default=0)
    a=p.parse_args()
    if not 1<=a.limit<=50 or a.offset<0:p.error('limit 1..50, offset >= 0')
    results=list(query(a))
    # Alternate the two libraries, preserving the order of each.
    left=[r for r in results if r['base']=='card']
    right=[r for r in results if r['base']=='observation']
    order=[pool[i] for i in range(max(len(left),len(right))) for pool in (left,right) if i<len(pool)]
    print(json.dumps(dict(cards=len(left),observations=len(right),results=order[a.offset:a.offset+a.limit]),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
