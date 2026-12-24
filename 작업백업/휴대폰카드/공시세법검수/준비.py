import json,re,sys,subprocess,os
s='/tmp/claude-0/s/364942225450/scratchpad/mix/s/'; ph='/home/user/공인중개사/휴대폰카드'
Q=json.load(open('/home/user/공인중개사/부동산공시법및세법/해설데이터.json'))
top={f"{d['round']}-{d['q']:02}":str(d['topic']).split('-')[0] for d in Q}
U=[str(i) for i in range(1,12)]
def cards():
    os.chdir(ph)
    subprocess.run(['python3','글모음.py',s+'카드글.txt']+['s'+u for u in U],check=True)
def split():
    t=open(s+'카드글.txt').read();R={};u=None
    for l in t.split('\n'):
        m=re.match(r'#{8}\s*(\d+)',l)
        if m: u=m[1];R[u]=[]
        if u: R[u].append(l)
    return R
what=sys.argv[1]; cards(); R=split()
os.makedirs(s+what,exist_ok=True)
keep=lambda a,p:[re.sub(r' \(기출.*','',l) if l.startswith('== ') else l for l in a if re.match(p,l)]
if what=='2차':
    for u in U:
        open(s+f'2차/카드_{u}.txt','w').write('\n'.join(R[u]))
        k=sorted(x for x in top if top[x]==u);open(s+f'2차/문항_{u}.txt','w').write(' '.join(k));print(u,len(k),len('\n'.join(R[u])))
if what=='3차':
    for u in U:
        a='\n'.join(R[u]);open(s+f'3차/{u}.txt','w').write(a);print(u,len(R[u]),len(a))
if what=='4차':
    a=[x for u in U for x in keep(R[u],r'########|== |\[(핵심|암기|한장|식)')];open(s+'4차/외울줄.txt','w').write('\n'.join(a));print('외울줄',len(a),sum(map(len,a)))
    L=open(s+'전체선택지.txt').read().rstrip('\n').split('\n')
    for g,r in zip('가나다라마',[(25,26,27),(28,29,30),(31,32),(33,34,35),(36,37)]):
        b=[l for l in L if int(l[:2]) in r];open(s+f'4차/선택지_{g}.txt','w').write('\n'.join(b));print(g,r,len(b))
if what[0]=='5' or what[0]>'5':
    L=open(s+'전체선택지.txt').read().rstrip('\n').split('\n');G={'가':['1','2','3'],'나':['4'],'다':['5'],'라':['6','7','8'],'마':['9','10'],'바':['11']}
    for k,v in G.items():
        a=[x for u in v for x in keep(R[u],r'########|== |\[(핵심|암기|함정|한장|식)')];b=[l for l in L if top[re.match(r'\d+-\d+',l)[0]] in v]
        open(s+f'{what}/줄_{k}.txt','w').write('\n'.join(a));open(s+f'{what}/선택지_{k}.txt','w').write('\n'.join(b));print(k,v,len(a),sum(map(len,a)),len(b))
if len(sys.argv)>2:
    old=set(open(s+sys.argv[2]).read().split('\n'));ch=[l for l in open(s+'카드글.txt').read().split('\n') if l and l not in old];open(s+f'{what}/바뀐줄.txt','w').write('\n'.join(ch));print('바뀐줄',len(ch))
