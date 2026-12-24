import re,json
P='①②③④⑤'
D={(int(d['round']),int(d['q'])):d for d in json.load(open('/home/user/공인중개사/공인중개사법령및실무/해설데이터.json'))}
off={};
for l in open('../전체선택지.txt'):
    m=re.match(r'(\d\d)-(\d\d)(\S+?) (\S) \| (.*)',l)
    if m and m[3]!='→': off[(int(m[1]),int(m[2]),m[3])]=(m[4],m[5])
law={(25,19,'②'):'다름(법 바뀜: 실무교육 28~32→45시간)',(28,36,'④'):'다름(법 바뀜: 주택 임대차 상한 0.8→0.6%)',(31,12,'③'):'다름(법 바뀜: 사업자등록증 게시 추가)'}
body=[];tot=dict(일치=0,다름=0,모름=0);qc=dict(맞음=0,정해지지않음=0,다름=[]);cnt=0
for r in (25,28,31,34,37):
    body.append(f'\n## {r}회\n| 문항 | 선택지 | 줄로 고른 답 | 공식 | 판정 | 떠오른 줄(문항 묶음) |\n|---|---|---|---|---|---|')
    s=dict(일치=0,다름=0,모름=0)
    for l in open(f'a{r}.txt'):
        q,a,ans,note=l.rstrip('\n').split('|',3); q=int(q)
        pre=(re.match(r'\((O=[^)]*)\)',a) or [None,''])[1]
        mine={}
        for k,v,x in re.findall(r'([1-5ㄱ-ㅎ]):(O|X|모름)(\([^)]*\))?',a): mine[P[int(k)-1] if k.isdigit() else k]=(v,x)
        ks=[k for k in off if k[0]==r and k[1]==q]
        oa=str(D[(r,q)]['official_answer'])
        if ans=='-': qc['정해지지않음']+=1
        elif sorted(re.findall(r'\d',ans))==sorted(re.findall(r'\d',oa)): qc['맞음']+=1
        else: qc['다름'].append((r,q,ans,oa))
        first=True
        for k in ks:
            v,x=mine.get(k[2],('모름','')); o=off[k][0]
            j='모름' if v=='모름' else '일치' if v==o else '다름'
            s[j]+=1;tot[j]+=1;cnt+=1
            t=f'정답: 줄 {ans} / 공식 {oa}. '+(pre+'. ' if pre else '')+note if first else ''
            body.append(f"| {r}-{q:02} | {k[2]} | {v}{x} | {o} | {law.get(k,j)} | {t.replace('|','/')} |"); first=False
    body.append(f'\n{r}회: 40문항, 선택지 {sum(s.values())}, {s}')
print(cnt,tot,qc)
open('body.md','w').write('\n'.join(body)); json.dump([cnt,tot,qc],open('sum.json','w'),ensure_ascii=False)
