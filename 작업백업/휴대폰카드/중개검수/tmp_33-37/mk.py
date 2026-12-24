import re
D='/tmp/claude-0/s/364942225450/scratchpad/mix/j/'
head=open(D+'tmp_33-37/head.md').read()
out=[];tot={'일치':0,'다름':0,'모름':0};Q=0;rows=[]
note={('34','25','②'):'줄의 오류 → 고칠 줄 1',('37','14','ㄷ'):'줄의 오류 → 고칠 줄 2',('36','33','ㄹ'):'법이 바뀜(줄이 지금 법으로 맞음)',('33','33','ㄱ'):'고칠 줄 4',('34','26','ㄱ'):'고칠 줄 4'}
for r in '33 34 35 36 37'.split():
    off={}
    for l in open(D+'전체선택지.txt'):
        m=re.match(r'(\d\d)-(\d\d)(\S+) (\S+) \| (.*)',l)
        if m and m[1]==r and m[3]!='→': off[(m[2],m[3])]=m[4]
    c=dict.fromkeys(tot,0);t=[]
    for l in open(D+f'tmp_33-37/{r}.txt'):
        a=l.rstrip('\n').split(' ',3)
        k='지문'+a[1] if a[1].isascii() and a[1].isdigit() else a[1]
        o=off.pop((a[0],k));v=a[2]
        j='모름' if v=='모름' else ('일치' if v[0]==o[0] or v[0] not in 'OX' else '다름')
        c[j]+=1
        n=note.get((r,a[0],k),'')
        t.append(f"| {a[0]} | {k} | {v} | {(a[3] if len(a)>3 else '').replace('|','/')} | {o} | {j}{' — '+n if n else ''} |")
    assert not off,off
    q=len({x.split('|')[1] for x in t});Q+=q
    for k in c: tot[k]+=c[k]
    rows.append(f"| {r}회 | {q} | {len(t)} | {c['일치']} | {c['다름']} | {c['모름']} |")
    out.append(f"\n## {r}회\n\n| 문항 | 선택지 | 고른 답 | 떠오른 줄 | 공식 답 | 판정 |\n|---|---|---|---|---|---|\n"+'\n'.join(t)+'\n')
n=sum(tot.values())
tab="| 회차 | 문항 | 선택지 | 일치 | 다름 | 모름 |\n|---|---|---|---|---|---|\n"+'\n'.join(rows)+f"\n| 합계 | {Q} | {n} | {tot['일치']} | {tot['다름']} | {tot['모름']} |\n"
open(D+'검수/섞어풀기_33-37.md','w').write(head.replace('{{표}}',tab)+''.join(out))
print(tab)
