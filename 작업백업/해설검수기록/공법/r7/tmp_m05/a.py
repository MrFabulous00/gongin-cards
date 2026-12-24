import re,sys,glob
A={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법','빈':'빈집및소규모주택정비에관한특례법'}
K={'법':'법률','령':'시행령','칙':'시행규칙'}
B='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
for s in sys.argv[1:]:
    p=s.split(':'); f,arts=p[0],p[1]; mx=int(p[2]) if len(p)>2 else 3500
    L=open(B+A[f[0]]+'_'+K[f[1]]+'.txt').read().split('\n')
    for a in arts.split(','):
        hit=False
        for i,x in enumerate(L):
            if re.match(r'^[#\s*]*'+re.escape(a)+r'[\s(]',x):
                j=i+1
                while j<len(L) and not re.match(r'^[#\s*]*제\d+조(의\d+)?[\s(]',L[j]) and not re.match(r'^#*\s*제\d+[장절]',L[j]): j+=1
                print('=== ',f,'\n'.join(y for y in L[i:j] if y.strip())[:mx]); hit=True; break
        if not hit: print('=== 없음',f,a)
