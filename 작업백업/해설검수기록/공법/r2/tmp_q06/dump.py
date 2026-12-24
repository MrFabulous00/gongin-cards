import json,re
J='/tmp/claude-0/s/364942225450/scratchpad/gb/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(J+'base1.json'))}
seen=set();cur=None
import sys
for l in open(J+'r2/q06.txt'):
    m=re.match(r'  \[q(\d+)\] (\S+) (\S+)',l)
    if not m: continue
    n,i,f=m.groups()
    if (i,f) in seen: continue
    seen.add((i,f))
ids=sorted({i for i,_ in seen}, key=lambda x:(int(x[:2]),int(x[3:])))
for i in ids:
    d=D[i]
    print(f"\n### {i} ans={d.get('answer')} | ask: {d.get('ask','')} | cc={d.get('current_change')} flag={(d.get('law_check') or {}).get('flag')}")
    for fi in sorted(f for a,f in seen if a==i):
        if 'basis' in fi: pass
        o=d
        for k in fi.split('.'): o=o[int(k)] if isinstance(o,list) else o[k]
        t=''
        if fi.startswith('choices'):
            c=d['choices'][int(fi.split('.')[1])]; t=f"«{c.get('text','')}» "
        print(f" {fi}: {t}→ {o}")
