import json,sys
R='/home/user/공인중개사/공인중개사법령및실무/'
D=json.load(open(R+'해설데이터.json'))
for d in D:
    k=f"{d['round']}-{d['q']:02}"
    if d['round']==25 or k in('28-27','32-34'):
        print('=====',k)
        def w(o,p):
            if isinstance(o,dict):
                for a,b in o.items(): w(b,p+'.'+a if p else a)
            elif isinstance(o,list):
                for i,b in enumerate(o): w(b,f'{p}.{i}')
            else: print(f'[{p}] {o}')
        w({a:b for a,b in d.items() if a not in('round','q')},'')
