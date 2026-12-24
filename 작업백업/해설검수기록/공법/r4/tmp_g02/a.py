import sys,re
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
M={'국':'국토의계획및이용에관한법률','개':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법','빈':'빈집및소규모주택정비에관한특례법','공':'공공주택특별법'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
for s in sys.argv[1:]:
    p=s.split('|'); L=open(f"{J}{M[p[0][0]]}_{K[p[0][1]]}.txt").read().split('\n')
    on=False;o=[]
    for x in L:
        if x.startswith('#'):
            on=bool(re.match(r'#+ 제'+p[1]+r'[ (]',x))
        if on: o.append(x)
    if len(p)>2: o=[x for i,x in enumerate(o) if i==0 or re.search(p[2],x)]
    print('== '+s); print('\n'.join(re.sub(r'<(개정|신설)[^>]*>','',x) for x in o))
