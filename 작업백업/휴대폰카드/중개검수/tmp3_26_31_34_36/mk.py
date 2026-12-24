import re,json
D='/tmp/claude-0/s/364942225450/scratchpad/mix/j/'
S={}
for l in open(D+'전체선택지.txt'):
    m=re.match(r'(\d\d)-(\d\d)(.+?) ([OX]) \| ',l)
    if m and m[3]!='→': S.setdefault((int(m[1]),int(m[2])),[]).append((m[3],m[4]))
d={(x['round'],x['q']):str(x['official_answer']) for x in json.load(open('/home/user/공인중개사/공인중개사법령및실무/해설데이터.json'))}
P='①②③④⑤'
LAW={(26,16):'당시 0.9% → 지금 0.7%',(26,17):'지역농협 보증 1천만원 → 2천만원',(26,18):'2천만원 → 3천만원 이하 벌금',(26,40):'부가세: 분양·전매는 포함',(31,12):'사업자등록증도 게시 대상이 됨',(36,33):'계약갱신요구권 칸이 권리관계로 옮겨감'}
KK={(26,40):'끌림(약함): ③, 주택 자금조달 줄. 바뀐 법 문항',(34,12):'끌림: ①(전속중개계약서 3년)·③(거래계약서 함께 서명 및 날인). ②로 정답이 나옴',(36,14):'끌림(약함): ㄷ, [3단원] "개설등록을 신청할 때 자격증 사본은 내지 않는다". 줄에 제도 이름이 있어 구별됨',(36,26):'끌림(약함): ⑤, 이행명령 → 이행강제금. "조치명령을 어긴 것은 형벌" 줄로 풀리고 ①로 정답이 나옴'}
T={'일치':0,'다름':0,'모름':0}; Q={'맞음':0,'못 정함':0,'바뀐 법으로 달라짐':0}; calc=[];out=[];tot=0;bad=[]
for r in (26,31,34,36):
    c=dict.fromkeys(T,0);rows=[]
    for l in open(D+f'tmp3_26_31_34_36/답_{r}.txt'):
        n,a,p,m=l.rstrip('\n').split('|',3);n=int(n);k=(r,n);a=a.split();off=S[k];tot+=len(off)
        q=''.join(P[int(z)-1] for z in re.findall(r'\d',d[k]))
        if len(a)==1 and a[0] in P:
            calc.append((f'{r}-{n:02}',len(off))); v='일치(정답 번호)' if a[0]==q else '다름'; mine=a[0]; of=q
        else:
            assert len(a)==len(off),k
            js=[]
            for x,(lb,o) in zip(a,off):
                j='모름' if x=='?' else '일치' if x==o else '다름'
                T[j]+=1;c[j]+=1;js.append((lb,x,o,j))
            mine=' '.join(f'{lb}{"모름" if x=="?" else x}' for lb,x,o,j in js); of=' '.join(o for lb,x,o,j in js)
            v=' '.join(f'{lb}{j}' for lb,x,o,j in js if j!='일치') or '모두 일치'
        if p in('모름',''): res='못 정함'
        elif k in LAW and k not in((26,16),): res='바뀐 법으로 달라짐'
        elif p==q: res='맞음'
        else: res='??'; bad.append((k,p,q))
        if res in Q:Q[res]+=1
        note='; '.join(x for x in(LAW.get(k) and '바뀐 법: '+LAW[k],KK.get(k)) if x)
        rows.append(f'| {r}-{n:02} | {mine} | {p} | {of} | {q} | {v} | {res} | {m} | {note} |')
    out.append(f'\n## {r}회 (일치 {c["일치"]} / 다름 {c["다름"]} / 모름 {c["모름"]}, 정답 번호로 견준 문항 제외)\n\n| 문항 | 미리 적은 답 | 고른 정답 | 공식 O/X | 공식 정답 | 판정 | 문항 결과 | 쓴 줄 | 비고 |\n|---|---|---|---|---|---|---|---|---|\n'+'\n'.join(rows))
print(T,Q,calc,tot,bad)
X=[l for l in out]
json.dump([T,Q,calc,tot,X],open(D+'tmp3_26_31_34_36/res.json','w'),ensure_ascii=False)
