import re,sys
sys.path.insert(0,'.')
import cmp as c
R={v:k for k,v in c.C.items()}
LAW={('26','16','4'),('26','17','ㄱ'),('26','18','ㄱ'),('26','40','1'),('29','06','3'),('29','25','1'),('32','15','4')}
EXP={('26','31'):[(x,'X','8-1 계산값이 ①(15만원)뿐이라 나머지는 X') for x in '2345'],
('29','34'):[('ㄱ','O','4-1 전속중개계약 3개월'),('ㄴ','O','운영규정 3개월'),('ㄷ','O','7-3 15일'),('ㄹ','?','-'),('ㅁ','O','업무정지 6개월')],
('32','24'):[('ㄱ','O','10-2 1년'),('ㄴ','O','10-2 2회'),('ㄷ','O','3-2 3년'),('ㄹ','O','7-3 3년')],
('32','35'):[('ㄱ','O','11-2 6천만원'),('ㄴ','O','11-2 30만원'),('ㄷ','O','11-2 30일')]}
tot={};rows={};cnt={}
for h in ('26','29','32','35'):
    d=c.off(h);out=[];n={};seen=set()
    P=[]
    for q,o,b,l in c.picks(h):
        q=q.zfill(2)
        if (h,q) in EXP and (h,q)!=('26','31'):
            P+= [(q,a,x,y) for a,x,y in EXP[(h,q)]] ; continue
        P.append((q,o,b,l))
        if (h,q)==('26','31'): P+=[(q,a,x,y) for a,x,y in EXP[(h,q)]]
    for q,o,b,l in P:
        t=d[(q,o)];assert (q,o) not in seen;seen.add((q,o))
        g=re.sub(r'\(.*','',b).replace('끌림:','')
        k='모름' if g=='?' else '일치' if g==t[0] else '다름'
        n[k]=n.get(k,0)+1
        note=k+(' · 법 개정(줄은 지금 법과 맞음)' if (h,q,o) in LAW else ' · 끌림' if '끌림' in b else '')
        out.append(f"| {q}{R.get(o,o)} | {l.replace('|','/')} | {b} | {t[0]} | {note} |")
        assert not((h,q,o) in LAW and k!='다름'),(h,q,o,k)
    miss=[k for k in d if k not in seen and k[1]!='→'];assert not miss,miss
    rows[h]=out;cnt[h]=n
    for k,v in n.items(): tot[k]=tot.get(k,0)+v
print(cnt,tot,sum(tot.values()))
head=open('head.txt',encoding='utf8').read()
s=head.replace('@TOT@',f"선택지 {sum(tot.values())}개: 일치 {tot['일치']} · 다름 {tot['다름']} · 모름 {tot['모름']}")
s=s.replace('@TBL@','\n'.join(f"| {h}회 | 40 | {sum(n.values())} | {n['일치']} | {n['다름']} | {n['모름']} |" for h,n in cnt.items()))
b=''
for h in rows: b+=f"\n## {h}회 (40문항)\n\n| 문항 | 떠오른 줄 | 고른 답 | 공식 답 | 판정 |\n|---|---|---|---|---|\n"+'\n'.join(rows[h])+'\n'
s=s.replace('@ROWS@',b)
open('../검수/섞어풀기2_26-29-32-35.md','w',encoding='utf8').write(s)
