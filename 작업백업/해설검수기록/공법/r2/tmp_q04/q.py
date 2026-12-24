import json,sys
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): w(v,p+[str(k)])
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+[str(i)])
    elif o not in (None,'',False): print('.'.join(p),':',o)
for a in sys.argv[1:]: print('=====',a); w(D[a],[])
