import sys,re,glob,os
W=int(os.environ.get("W","330"))
B='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
S={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','령':'시행령','칙':'시행규칙'}
for a in sys.argv[1:]:
    p=a.split(':'); f=B+S.get(p[0][0],'')+'_'+K[p[0][1]]+'.txt'
    art=p[1]; pat=p[2] if len(p)>2 else None
    t=open(f).read().split('\n')
    on=False;print('=====',a)
    for l in t:
        m=re.match(r'#+ *제(\d+)조(의(\d+))?[ (]',l)
        if m:
            k=m.group(1)+('-'+m.group(3) if m.group(3) else '')
            on=(k==art)
        if l.strip().startswith('부칙') or l.startswith('## 부칙'): on=False
        if l.startswith("제") and not l.startswith("제1항"): on=False
        if on and l.strip() and (not pat or re.search(pat,l)): print(l[:W])
