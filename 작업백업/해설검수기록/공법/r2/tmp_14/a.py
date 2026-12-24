import sys,re
L={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법','부':'부동산거래신고등에관한법률','택':'택지개발촉진법'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
base='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
for a in sys.argv[1:]:
    p=a.split(':'); f,arts=p[0],p[1]; mx=20000
    t=open(base+L[f[0]]+'_'+K[f[1]]+'.txt').read()
    for n in arts.split(','):
        m=re.search(r'(?m)^\W*제'+re.sub(r'의',r'조의',n,count=1)+(r'' if '의' in n else '조')+r'\s*\(.*?(?=^\W*제\d+조(의\d+)?\s*\(|^\W*제\d+(장|절)|\Z)',t,re.S)
        print('=====',f,n); print(re.sub(r'\n\s*\n','\n',m.group(0))[:mx] if m else 'NONE')
