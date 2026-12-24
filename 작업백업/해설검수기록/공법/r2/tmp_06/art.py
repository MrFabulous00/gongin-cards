import sys,re,glob
J='/tmp/claude-0/s/364942225450/scratchpad/gb'
S={'국':'국토의계획및이용에관한법률','개':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
f=sys.argv[1]
p=f'{J}/법조문/{S.get(f[0],f[0])}_{K[f[1]]}.txt' if len(f)==2 else f'{J}/법조문/{f}.txt'
t=open(p).read()
arts=re.split(r'(?m)^(?=#+ )',t)
for a in sys.argv[2:]:
    for x in arts:
        if re.match(r'#+ '+re.escape(a)+r'[ (]',x):print(f'<<{f}>>',re.sub(r' <개정[^>]*>','',x).strip()[:6000]);break
    else: print('없음',a)
