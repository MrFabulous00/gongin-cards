import json,re,sys
R='/home/user/공인중개사/부동산공법/';D=json.load(open(R+'해설데이터.json'));S=json.load(open(R+'단원요약.json'))
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from w(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from w(v,p+f'.{i}')
    elif isinstance(o,str): yield p,o
r=re.compile(sys.argv[1]); non7='-n' in sys.argv; n=0
for d in D+S:
    if 'q' in d:
        i=f"{d['round']}-{d['q']:02}"
        if non7 and str(d['topic']).startswith('7'): continue
        fl=(d.get('law_check') or {}).get('flag')
    else:
        i='S'+str(d['unit']); fl=1
        if non7 and d['unit']==7: continue
    for p,v in w(d,''):
        if p in('image',): continue
        for s in re.split(r"(?<=[다요]\.)\s+|\n",v):
            if r.search(s): n+=1; print(f"[{i} {p}{'' if fl or not p.startswith('law') else ' (안찍힘)'}] {s[:330]}")
print(n)
