"""pair.py <출력폴더> : 규칙 문장마다 다른 문항의 비슷한 선택지를 붙인 대조표. a01~ = 핵심어·요령·단원요약, b01~ = 개념"""
import json,re,sys,os,math
from collections import Counter,defaultdict
out=sys.argv[1]; NA=int(sys.argv[2]); NB=int(sys.argv[3]); os.makedirs(out,exist_ok=True); R='/home/user/공인중개사/민법/'
D=json.load(open(R+'해설데이터.json')); S=json.load(open(R+'단원요약.json'))
D.sort(key=lambda d:(tuple(map(int,d['topic'].split('-'))),-d['round'],d['q']))
sp=lambda t:[x.strip() for x in re.split(r'(?<=[다요X]\.)\s+|\n',t or '') if x.strip()]
def toks(t):
    t=re.sub(r'\([^)]*(제\d+조|판례)[^)]*\)','',t); w=re.findall(r'[가-힣]+',t); s=set()
    for x in w:
        for i in range(len(x)-1): s.add(x[i:i+2])
    return s
C=[]
for d in D:
    i=f"{d['round']}-{d['q']:02}"
    for c in d['choices']: C.append((i,c['label'],c['ox'],c['why'],toks(c['why']+' '+d['keypoint'])))
df=Counter(b for c in C for b in c[4]); N=len(C); idf={b:math.log(N/n) for b,n in df.items()}
inv=defaultdict(list)
nm=[]
for k,c in enumerate(C):
    nm.append(math.sqrt(sum(idf[b]**2 for b in c[4])) or 1)
    for b in c[4]: inv[b].append(k)
def top(t,own,n):
    q=toks(t); sc=defaultdict(float)
    for b in q:
        if b in idf and idf[b]>1.2:
            for k in inv[b]: sc[k]+=idf[b]**2
    r=[];per=Counter()
    for k,v in sorted(((k,v/nm[k]**.6) for k,v in sc.items()),key=lambda x:-x[1]):
        c=C[k]
        if c[0]==own or per[c[0]]>=2: continue
        per[c[0]]+=1; r.append(c)
        if len(r)==n: break
    return r
def flat(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items():
            if k not in('unit','id','title','term','name'): yield from flat(v,p+'.'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from flat(v,f'{p}.{i}')
    elif isinstance(o,str): yield p[1:],o
A=[];B=[]
for s in S:
    for p,t in flat(s):
        tm=s['keywords'][int(p.split('.')[1])].get('term','')+': ' if p.startswith('keywords') else ''
        for x in sp(t):
            if len(x)>8: A.append((f"S{s['unit']}",p,tm+x))
for d in D:
    i=f"{d['round']}-{d['q']:02}"
    A.append((i,'keypoint',d['keypoint']))
    A+= [(i,'tip',x) for x in sp(d['tip'])]
    B+= [(i,'concept',x) for x in sp(d['concept']) if not x.startswith('예')]
def write(L,pre,n,k):
    bl=[]
    for num,(i,f,t) in enumerate(L,1):
        o=[f"\n[{pre}{num}] {i} {f} ▶ {t}"]+[f"   {c[0]}{c[1]} {c[2]} {c[3][:95]}" for c in top(t,i,k)]; bl.append('\n'.join(o))
    tot=sum(map(len,bl)); parts=[[] for _ in range(n)]; acc=0
    for b in bl: parts[min(n-1,int(acc/tot*n))].append(b); acc+=len(b)
    for j,p in enumerate(parts,1): x='\n'.join(p); open(f'{out}/{pre}{j:02}.txt','w').write(x); print(pre,j,len(p),len(x),p[0].split()[1],p[-1].split()[1])
write(A,'a',NA,8); write(B,'b',NB,5)
