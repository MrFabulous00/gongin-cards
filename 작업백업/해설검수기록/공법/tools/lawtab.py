"""조문 대조표: 조문 원문 아래에 그 조문을 든 해설 문장을 모은다. lawtab.py <출력폴더> <묶음수>"""
import json,re,sys,os,collections
B='/tmp/claude-0/s/364942225450/scratchpad/gb/'; out=sys.argv[1]; NP=int(sys.argv[2])
Z={'국토':'국토의계획및이용에관한법률','개발':'도시개발법','정비':'도시및주거환경정비법','건축':'건축법','주택':'주택법','농지':'농지법','거래':'부동산거래신고등에관한법률','소규모':'빈집및소규모주택정비에관한특례법','분양':'건축물의분양에관한법률','공원':'도시공원및녹지등에관한법률','공익':'공익사업을위한토지등의취득및보상에관한법률','수정':'수도권정비계획법','기금':'주택도시기금법','공주':'공공주택특별법','공관':'공동주택관리법','토규':'토지이용규제기본법','집합':'집합건물의소유및관리에관한법률','민법':'민법','건관':'건축물관리법'}
F={}
for k,v in Z.items():
    for s,n in (('','법률'),('령','시행령'),('칙','시행규칙')):
        if os.path.exists(B+f'법조문/{v}_{n}.txt'): F[k+s]=f'{v}_{n}'
for k,g in (('공급','주택공급'),('피난','건축물의피난'),('시설','도시ㆍ군계획시설의결정'),('분양가','공동주택분양가격'),('건설','주택건설기준등에관한규정'),('건설칙','주택건설기준등에관한규칙')):
    x=[f for f in os.listdir(B+'법조문') if f.startswith(g)]
    if x: F[k]=x[0][:-4]
A={}
for k,f in F.items():
    t=open(B+f'법조문/{f}.txt').read()
    for m in re.finditer(r'##### (제\d+조(?:의\d+)?)(.*?)(?=\n#|\Z)',t,re.S): A[(k,m[1])]=re.sub(r'\n+','\n',m[1]+m[2]).strip()
print(collections.Counter(k for k,_ in A))
NM=[('국토의 계획 및 이용에 관한 법률','국토'),('국토계획법','국토'),('도시개발법','개발'),('도시 및 주거환경정비법','정비'),('도시정비법','정비'),('건축법','건축'),('주택법','주택'),('농지법','농지'),('부동산 거래신고','거래'),('부동산거래신고법','거래'),('소규모주택','소규모'),('건축물의 분양에 관한','분양'),('건축물분양법','분양'),('도시공원 및 녹지','공원'),('도시공원법','공원'),('공익사업을 위한','공익'),('토지보상법','공익'),('수도권정비계획법','수정'),('주택도시기금법','기금'),('공공주택 특별법','공주'),('공공주택특별법','공주'),('공동주택관리법','공관'),('토지이용규제','토규'),('집합건물','집합'),('민법','민법'),('건축물관리법','건관'),('주택공급에 관한 규칙','공급'),('주택공급규칙','공급'),('피난ㆍ방화','피난'),('피난·방화','피난'),('방화구조 등의 기준에 관한 규칙','피난'),('피난방화규칙','피난'),('도시ㆍ군계획시설의 결정','시설'),('도시·군계획시설의 결정','시설'),('분양가격의 산정','분양가'),('주택건설기준 등에 관한 규정','건설'),('주택건설기준 등에 관한 규칙','건설칙')]
D=json.load(open('/home/user/공인중개사/부동산공법/해설데이터.json')); S=json.load(open('/home/user/공인중개사/부동산공법/단원요약.json'))
sp=lambda t:[s.strip() for s in re.split(r'(?<=[.])\s+|\n',t) if s.strip()]
DF={1:'국토',2:'국토',3:'국토',4:'개발',5:'정비',6:'건축',7:'주택',8:'농지'}
G=collections.defaultdict(list); un=[]
def scan(i,topic,fld,t,ctx,df):
    cur=df; suf=''
    for s in sp(t):
        pos=[(m.start(),'L',v) for n,v in NM for m in re.finditer(re.escape(n),s)]
        pos+=[(m.start(),'S','령' if m[0]=='시행령' else '칙') for m in re.finditer('시행령|시행규칙',s)]
        pos+=[(m.start(),'B','') for m in re.finditer(r'(?<![가-힣])(같은 )?법(?= ?제\d)',s)]
        pos+=[(m.start(),'A',m[0]) for m in re.finditer(r'제\d+조(?:의\d+)?',s)]
        suf=''
        for _,a,v in sorted(pos):
            if a=='L': cur=v;suf=''
            elif a=='S': suf=v
            elif a=='B': suf=''
            else:
                k=(cur+suf,v)
                if k not in A: un.append((i,fld,k,s[:160])); continue
                e=f'{i} {fld} ▶ {s}'
                if e not in G[k]: G[k].append(e)
for d in D:
    i=f"{d['round']}-{d['q']:02}"; al=' '.join([d['ask'],d['concept'],d['keypoint'],d['law_check'].get('basis') or '']); u=int(d['topic'].split('-')[0]); df=DF[u]
    for k in('keypoint','concept','tip'): scan(i,d['topic'],k,d.get(k) or '',al,df)
    for n,c in enumerate(d['choices']): scan(i,d['topic'],f"choices.{n}.why {c['label']}{c['ox']}",c['why'],al,df)
    if d['law_check'].get('flag'): scan(i,d['topic'],'law_check.note',d['law_check'].get('note') or '',al,df); scan(i,d['topic'],'law_check.basis',d['law_check'].get('basis') or '',al,df)
    for n,c in enumerate(d['steps']): scan(i,d['topic'],f'steps.{n}',c,al,df)
for s in S:
    for a in re.findall(r'"((?:[^"\\]|\\.)*)"',json.dumps(s,ensure_ascii=False)): scan('S'+str(s['unit']),'', '요약',a,'',DF[int(s['unit'])])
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
