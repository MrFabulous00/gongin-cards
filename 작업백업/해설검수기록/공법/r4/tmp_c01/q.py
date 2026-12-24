import json,sys
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
SK={'id','round','q','sources','law_status'}
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): w(v,(p+'.' if p else '')+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+f'.{i}')
    elif o not in (None,''): print(f'[{p}] {o}')
for a in sys.argv[1:]:
    print('########',a); d=D[a]; w({k:v for k,v in d.items() if k not in SK},'')
