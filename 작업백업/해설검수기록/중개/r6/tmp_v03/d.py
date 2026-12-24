import json,sys
R='/home/user/공인중개사/공인중개사법령및실무/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from w(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from w(v,p+f'.{i}')
    elif o not in (None,'',[]): yield p,o
skip=('id','round','q','subject')
for i in sys.argv[1:]:
    print('=====',i)
    for p,t in w(D[i],''):
        if p in skip or p.startswith('image'): continue
        print(f'[{p}] {t}')
