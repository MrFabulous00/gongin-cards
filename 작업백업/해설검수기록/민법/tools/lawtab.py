"""조문 대조표: 조문 원문 아래에 그 조문을 든 해설 문장을 모은다. lawtab.py <출력폴더> <묶음수>"""
import json,re,sys,collections
B='/tmp/claude-0/s/364942225450/scratchpad/mc/'; out=sys.argv[1]; NP=int(sys.argv[2])
F={'민법':'민법_법률','주임법':'주택임대차보호법_법률','상임법':'상가건물임대차보호법_법률','집합':'집합건물의소유및관리에관한법률_법률','가담':'가등기담보등에관한법률_법률','실명':'부동산실권리자명의등기에관한법률_법률','민집':'민사집행법_법률','부등':'부동산등기법_법률','약관':'약관의규제에관한법률_법률','공익':'공익사업을위한토지등의취득및보상에관한법률_법률','거래':'부동산거래신고등에관한법률_법률'}
A={}
for k,f in F.items():
    t=open(B+f'법조문/{f}.txt').read()
    for m in re.finditer(r'##### (제\d+조(?:의\d+)?)(.*?)(?=\n#|\Z)',t,re.S): A[(k,m[1])]=re.sub(r'\n+','\n',m[1]+m[2]).strip()
print(collections.Counter(k for k,_ in A))
NM=[('주택임대차보호법','주임법'),('상가건물 임대차보호법','상임법'),('집합건물의 소유 및 관리','집합'),('집합건물법','집합'),('가등기담보','가담'),('가담법','가담'),('부동산 실권리자명의','실명'),('실명법','실명'),('민사집행법','민집'),('부동산등기법','부등'),('약관의 규제','약관'),('약관법','약관'),('공익사업','공익'),('토지보상법','공익'),('부동산 거래신고','거래'),('민법','민법')]
D=json.load(open('/home/user/공인중개사/민법/해설데이터.json')); S=json.load(open('/home/user/공인중개사/민법/단원요약.json'))
sp=lambda t:[s.strip() for s in re.split(r'(?<=[.])\s+|\n',t) if s.strip()]
G=collections.defaultdict(list); un=[]
def scan(i,topic,fld,t,ctx,df):
    cur=df
    for s in sp(t):
        pos=[(m.start(),('L',v)) for n,v in NM for m in re.finditer(re.escape(n),s)]+[(m.start(),('A',re.sub('§',"제",m[0])+('조' if m[0][0]=='§' else ''))) for m in re.finditer(r'제\d+조(?:의\d+)?|§\d+',s)]
        for _,(a,v) in sorted(pos):
            if a=='L': cur=v
            else:
                k=(cur,v)
                if k not in A: un.append((i,fld,k,s)); continue
                e=f'{i} {fld} ▶ {s}'
                if e not in G[k]: G[k].append(e)
for d in D:
    i=f"{d['round']}-{d['q']:02}"; al=' '.join([d['ask'],d['concept'],d['keypoint'],d['law_check'].get('basis') or '']); df='민법'
    if d['topic'].startswith('11-'):
        c=collections.Counter(v for n,v in NM for _ in re.finditer(re.escape(n),al) if v!='민법')
        if c: df=c.most_common(1)[0][0]
    for k in('keypoint','concept','tip'): scan(i,d['topic'],k,d.get(k) or '',al,df)
    for n,c in enumerate(d['choices']): scan(i,d['topic'],f"choices.{n}.why {c['label']}{c['ox']}",c['why'],al,df)
    for n,c in enumerate(d['steps']): scan(i,d['topic'],f'steps.{n}',c,al,df)
for s in S:
    for a in re.findall(r'"((?:[^"\\]|\\.)*)"',json.dumps(s,ensure_ascii=False)): scan('S'+s['unit'],'', '요약',a,'','민법')
ks=sorted(G,key=lambda k:(list(F).index(k[0]),[int(x) for x in re.findall(r'\d+',k[1])]))
blk=[]
for k in ks: blk.append(f"\n======== [{k[0]}] {A[k][:1500]}\n"+'\n'.join('  - '+x for x in G[k]))
tot=sum(map(len,blk)); acc=0; parts=[[] for _ in range(NP)]
for b in blk: parts[min(NP-1,int((acc+len(b)/2)/tot*NP))].append(b); acc+=len(b)
n=0
for p,bs in enumerate(parts,1):
    t='\n'.join(bs); c=[0]
    def f(m): global n; n+=1; return f'  [q{n}] '
    a=n+1; t=re.sub(r'(?m)^  - ',f,t); open(f'{out}/q{p:02}.txt','w').write(t); print(f'q{p:02}',len(t),f'q{a}~q{n}',bs[0][10:30].strip(),bs[-1][10:30].strip())
print('조문을 못 찾은 것',len(un)); 
for u in un: print(u)
