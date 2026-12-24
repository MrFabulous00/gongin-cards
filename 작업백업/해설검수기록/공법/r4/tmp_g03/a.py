import re,sys,os
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
S={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법','기':'주택도시기금법','거':'부동산거래신고등에관한법률'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
for a in sys.argv[1:]:
    p=a.split('/'); f=J+S[p[0][0]]+'_'+K[p[0][1]]+'.txt'
    if len(p[0])>2: f=J+'앞으로시행/'+S[p[0][0]]+'_'+K[p[0][1]]+'_'+p[0][2:]+'.txt'
    L=open(f).read().split('\n'); on=0
    print('=====',a)
    for l in L:
        if l.startswith('#'): on=bool(re.match(r'#+ 제'+p[1]+r'[ (]|#+ 제'+p[1]+'$',l))
        if on and (len(p)<3 or l.startswith('#') or re.search(p[2],l)): print(l)
