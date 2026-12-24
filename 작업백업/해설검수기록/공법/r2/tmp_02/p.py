import json,sys
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
D.update({'S'+str(s['unit']):s for s in json.load(open(R+'단원요약.json'))})
def w(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): w(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,f'{p}.{i}')
    elif isinstance(o,str): print(f'[{p}] {o}')
for i in sys.argv[1:]: print('##',i); w(D[i])
