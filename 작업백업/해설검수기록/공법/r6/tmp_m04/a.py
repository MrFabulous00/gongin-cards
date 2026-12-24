import re,sys
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
N={'도':'도시개발법','정':'도시및주거환경정비법','국':'국토의계획및이용에관한법률','건':'건축법','주':'주택법','농':'농지법','거':'부동산거래신고등에관한법률'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
for a in sys.argv[1:]:
    p=a.split(':'); L=open(J+N[p[0][0]]+'_'+K[p[0][1]]+'.txt').read().split('\n')
    pat=re.compile(p[2]) if len(p)>2 and p[2] else None
    out=[];on=False
    for l in L:
        m=re.match(r'#+ (제\d+조(의\d+)?)',l)
        if re.match(r'#+ ',l): on=bool(m and m[1]=='제'+p[1].replace('의','조의') + ('' if '의' in p[1] else '조'))
        if on and l.strip(): out.append(l.strip())
    print('=='+a)
    for l in out:
        if not pat or pat.search(l) or l.startswith('#'): print(l[:600])
