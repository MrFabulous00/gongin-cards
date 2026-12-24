import json,re,sys
g='/tmp/claude-0/s/364942225450/scratchpad/mix/g/';o=sys.argv[1];base=sys.argv[2]
top={f"{d['round']}-{d['q']:02}":str(d['topic'])[0] for d in json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json'))}
G={'가':'12','나':'38','다':'4','라':'5','마':'6','바':'7'}
t=open(g+'카드글.txt').read();U={};u=None
for l in t.split('\n'):
    m=re.match(r'#{8}.*?(\d)',l)
    if m: u=m[1];U[u]=[]
    if u and re.match(r'########|== |\[(핵심|암기|함정|한장|식)',l): U[u].append(re.sub(r' \(기출.*','',l) if l.startswith('== ') else l)
L=[l for l in open(g+'전체선택지.txt').read().rstrip('\n').split('\n')]
tot=0
for k,v in G.items():
    a=[x for c in v for x in U[c]];b=[l for l in L if top[re.match(r'\d+-\d+',l)[0]] in v];tot+=len(b)
    open(g+f'{o}/줄_{k}.txt','w').write('\n'.join(a));open(g+f'{o}/선택지_{k}.txt','w').write('\n'.join(b))
    print(k,v,len(a),sum(map(len,a)),len(b),sum(map(len,b)))
print(tot,len(L))
old=set(open(g+base).read().split('\n'));ch=[l for l in t.split('\n') if l and l not in old]
open(g+f'{o}/바뀐줄.txt','w').write('\n'.join(ch));print('바뀐줄',len(ch))
