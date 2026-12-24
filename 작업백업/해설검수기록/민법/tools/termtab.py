"""용어별 대조표: 같은 용어를 설명한 문장을 한곳에 모은다. termtab.py <폴더> <묶음수>"""
import json,re,sys
B='/home/user/공인중개사/민법/'; D=json.load(open(B+'해설데이터.json')); S=json.load(open(B+'단원요약.json')); out,NP=sys.argv[1],int(sys.argv[2])
sp=lambda t:[s.strip() for s in re.split(r'(?<=[.])\s+|\n',t) if s.strip()]
T=[]
seen=set()
for s in S:
    for k in s['keywords']:
        for w in re.split(r'[·,]',re.sub(r'\(.*?\)|§.*','',k['term'])):
            w=w.strip()
            if len(w)>1 and w not in seen: seen.add(w); T.append((int(s['unit']),w))
extra={1:['사회질서','효력규정','유증','동기','폭리'],2:['은닉','동기의 착오','기망','강박','도달','발신'],3:['대리권 남용','각자대리','공동대리','수권행위','자기계약','쌍방대리','복대리','무권대리인'],4:['소급','조건','기한','취소권자','무권리자','일부무효','토지거래허가','허가구역'],5:['공신력','일물일권','온천','등기청구권','혼동','공시','대위','말소','퇴거'],6:['선의 점유자','악의 점유자','침탈','점유보조자','점유매개','주위토지통행권','경계표','첨부','지분','공유물분할','과반수','합유','총유','공유'],7:['담보지상권','구분지상권','전전세','승역지','요역지','통행지역권','전세금','전세권자'],8:['피담보채권','혼동','물상보증인','후순위','확정','경매','압류'],9:['약관','쌍무계약','편무계약','유상계약','무상계약','낙성계약','요물계약','청약','승낙','이행지체','이행불능','이행거절','최고','채권자지체','손해배상액의 예정','요약자','낙약자','수익자','대가관계','기본관계'],10:['증약금','위약금','중도금','타인의 권리','하자담보','수량','임대차','임차권의 양도','비용상환','차임','보증금','필요비','유익비'],11:['확정일자','소액임차인','전입신고','관리단','관리인','규약','재건축','대지권','공용부분','양도담보','귀속청산','등기명의신탁','계약명의신탁','수탁자','신탁자','횡령','명의신탁']}
for u,L in extra.items():
    for w in L:
        if w not in seen: seen.add(w); T.append((u,w))
cells=[]
for d in D:
    i=f"{d['round']}-{d['q']:02}"
    for f in('keypoint','ask','concept','tip'): cells+= [(i,f,s) for s in sp(d.get(f) or '')]
    for n,c in enumerate(d['choices']): cells+=[(i,f"choices.{n}.why {c['ox']}",s) for s in sp(c['why'])]
for s in S:
    cells+=[(f"S{s['unit']}",'overview',x) for x in sp(s['overview'])]
    cells+=[(f"S{s['unit']}",f'keywords.{n}.meaning',f"{k['term']}: {k['meaning']}") for n,k in enumerate(s['keywords'])]
    cells+=[(f"S{s['unit']}",f'traps.{n}',x) for n,x in enumerate(s.get('traps',[]))]
    for j,x in enumerate(s['topics']):
        for kk in x:
            if isinstance(x[kk],list): cells+=[(f"S{s['unit']}",f'topics.{j}.{kk}.{m}',y) for m,y in enumerate(x[kk]) if isinstance(y,str)]
def isdef(w,s):
    e=re.escape(w)
    return re.search(rf"{e}['’\"]?\s*(\([^)]*\))?['’]?\s*(이란|란|은|는|이라|라고 하|이라 하|라 한|을 뜻|= |: )",s) or re.search(rf"{e}['’]?\([^)]*[가-힣][^)]*\)",s) or re.search(rf"\(\s*{e}\s*\)",s) or re.search(rf"[^.]{{6,}}(권리|계약|제도|것|행위|돈|사람|경우|점유|물권|원칙)(이|을|를|가)? ['‘]?{e}",s)
G=[];tot=0
for u,w in sorted(T,key=lambda x:x[0]):
    L=[];sn=set()
    for i,f,s in cells:
        if w in s and isdef(w,s) and s not in sn: sn.add(s); L.append((i,f,s))
    if L: G.append((u,w,L)); tot+=sum(len(x[2])+25 for x in L)
acc=0;P=[[] for _ in range(NP)]
for g in G:
    n=sum(len(x[2])+25 for x in g[2]); P[min(NP-1,int((acc+n/2)/tot*NP))].append(g); acc+=n
k=0
for q,p in enumerate(P,1):
    o=[];a=k+1
    for u,w,L in p:
        o.append(f'\n#### {w} ({len(L)}문장, 단원 {u})')
        for i,f,s in L: k+=1; o.append(f'[t{k}] {i} {f} | {s}')
    t='\n'.join(o); open(f'{out}/t{q:02}.txt','w').write(t); print(q,len(t),len(p),'용어',f't{a}~t{k}',p[0][1],p[-1][1])
