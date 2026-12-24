import json,sys
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json'))}
def w(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): w(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,f'{p}.{i}')
    elif isinstance(o,str) and o and p not in('subject',): print(f'[{p}] {o}')
    elif isinstance(o,bool) and o: print(f'[{p}] {o}')
for q in sys.argv[1:]:
    print('=====',q); w(D[q])
