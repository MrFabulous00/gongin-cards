import json,sys
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}; D.update({'S'+str(s['unit']):s for s in json.load(open(R+'단원요약.json'))})
def p(o,k=''):
    if isinstance(o,dict):
        for a,b in o.items(): p(b,k+'.'+a)
    elif isinstance(o,list):
        for a,b in enumerate(o): p(b,k+'.'+str(a))
    elif o not in (None,''): print(k[1:],':',o)
for i in sys.argv[1:]: print('=====',i); p(D[i])
