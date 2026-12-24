import re,sys
r=sys.argv[1]; inv=set(sys.argv[2].split(',')) if len(sys.argv)>2 else set()
off={}
for l in open('../전체선택지.txt'):
    m=re.match(r'(\d+)-(\d+)(.) ([OX])',l)
    if m and m[1]==r: off[(m[2],m[3])]=m[4]
cnt={'일치':0,'다름':0,'모름':0}; out=[];seen=set()
for l in open(f'a{r}.txt'):
    p=l.rstrip('\n').split('|'); q=p[0][:2]; note=p[0][2:]
    for c in p[1:]:
        k,a,t=c[0],c[1],c[2:].strip(); o=off.get((q,k),'-'); seen.add((q,k))
        if q in inv and o in 'OX': o2='X' if o=='O' else 'O'
        else: o2=o
        j='모름' if a=='?' else ('일치' if a==o2 else '다름'); cnt[j]+=1
        out.append(f'| {q}{note} {k} | {t or "줄 없음"} | {a if a!="?" else "모름"} | {o2} | {j} |')
        if j=='다름': print(q,k,a,o2,t)
print(cnt,sum(cnt.values()))
print('빠짐',[k for k in off if k not in seen and k[1]!='→'])
open(f'out{r}.md','w').write(f'## {r}회\n| 문항 | 떠오른 줄 | 내 답 | 공식 | 판정 |\n|---|---|---|---|---|\n'+'\n'.join(out)+'\n')
