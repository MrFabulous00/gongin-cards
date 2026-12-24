import json,sys
R='/home/user/공인중개사/부동산공법/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
def w(o,p,flt):
    if isinstance(o,dict):
        for k,v in o.items(): w(v,p+[k],flt)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+[str(i)],flt)
    else:
        n='.'.join(p)
        if not flt or any(f in n for f in flt): print(f'  [{n}] {o}')
flt=[x for x in sys.argv[2].split(',') if x] if len(sys.argv)>2 else []
for i in sys.argv[1].split(','): print('=====',i); w(D[i],[],flt)
