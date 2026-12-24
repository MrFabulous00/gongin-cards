import json,sys,os
W,prev,new,s=sys.argv[1:5]
D=json.load(open(s+'/해설데이터.json'))
P=json.load(open(f'{W}/{prev}/25.json')); print(type(P).__name__,len(P),list((P[0] if isinstance(P,list) else P).keys()))
os.makedirs(f'{W}/{new}',exist_ok=True)
keys=list(P[0].keys())
for r in range(25,38):
    L=[{k:x[k] for k in keys if k in x} for x in D if int(x['round'])==r]
    assert len(L)==40
    json.dump(L,open(f'{W}/{new}/{r}.json','w'),ensure_ascii=False,indent=1)
open(f'{W}/{new}/summary.json','w').write(open(s+'/단원요약.json').read())
