import json,re,sys
R='/home/user/공인중개사/공인중개사법령및실무/'
out=open(sys.argv[1],'w')
def w(o,p):
    if isinstance(o,dict):
        for k,v in o.items(): yield from w(v,p+'.'+k if p else k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from w(v,p+f'.{i}')
    elif o is not None: yield p,str(o).replace('\n',' // ')
for d in json.load(open(R+'해설데이터.json')):
    i=f"{d['round']}-{d['q']:02}"
    for p,t in w(d,''):
        if p in('id','round','q'):continue
        print(f"{i} {p}| {t}",file=out)
for s in json.load(open(R+'단원요약.json')):
    for p,t in w(s,''): print(f"S{s['unit']} {p}| {t}",file=out)
