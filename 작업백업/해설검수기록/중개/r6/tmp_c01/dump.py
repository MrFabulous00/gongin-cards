import json,re
R='/home/user/공인중개사/공인중개사법령및실무/'
D={f"{d['round']}-{d['q']:02}":d for d in json.load(open(R+'해설데이터.json'))}
ids=[]
for l in open('../c01.txt'):
    m=re.match(r'#### (\S+) ',l)
    if m and m[1] not in ids: ids.append(m[1])
def w(o,p,out):
    if isinstance(o,dict):
        for k,v in o.items(): w(v,f'{p}.{k}' if p else k,out)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,f'{p}.{i}',out)
    elif o not in (None,'',[]): out.append(f'[{p}] {o}')
out=[]
for i in ids:
    if i[0]=='S': continue
    out.append(f'\n######## {i}'); w(D[i],'',out)
open('q.txt','w').write('\n'.join(out)); print(len(ids),ids)
