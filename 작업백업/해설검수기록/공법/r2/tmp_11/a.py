import sys,re,glob
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
S={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
for a in sys.argv[1:]:
    n,k=a.split(':')[0],a.split(':')[1]
    f=J+(S[n[0]]+'_'+K[n[1]] if n[0] in S and len(n)==2 else n)+'.txt'
    L=[re.sub(r'\\([.\-*_\[\]()~])',r'\1',x).strip() for x in open(f).read().split('\n') if x.strip()]
    on=0;done=0
    for x in L:
        m=re.match(r'^#*\s*(제\d+조(?:의\d+)?)[ (]',x)
        if m or re.match(r'^#',x): on= bool(m and m[1]=='제'+k and not done); done=done or on
        if on: print(re.sub(r' ?<(개정|신설)[^>]*>','',x)[:900])
    print('-----')
