import json,sys
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']}":d for d in json.load(open(R+'해설데이터.json'))}
S={'S'+str(s['unit']):s for s in json.load(open(R+'단원요약.json'))}
skip={'image','topic','question_type','law_status','round','id','round','q','subject'}
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from w(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from w(v,p+f'.{i}')
    else: yield p,o
for i in sys.argv[1:]:
    print('=====',i)
    d=D.get(i) or S[i]
    for p,t in w(d,''):
        if p in skip: continue
        print(f'[{p}] {t}')
