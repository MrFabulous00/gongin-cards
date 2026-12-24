import re,sys,glob
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
A={'국':'국토의계획및이용에관한법률','개':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
for a in sys.argv[1:]:
    p=a.split(':'); f=J+A[p[0][0]]+'_'+K[p[0][1]]+'.txt'
    L=open(f).read().split('\n'); lim=int(p[2]) if len(p)>2 else 1500
    n=p[1]; m=re.match(r'(\d+)(의\d+)?$',n); pat=re.compile(r'^#*\s*\**제'+m[1]+'조'+(m[2] or '')+r'(?!의)[ (\*]')
    ok=False
    for i,x in enumerate(L):
        if pat.match(x):
            o=[x]
            for y in L[i+1:]:
                if re.match(r'^#*\s*\**제\d+조(의\d+)?[ (]',y) or y.startswith('#'): break
                if y.strip(): o.append(y.strip())
            t='\n'.join(o); print('=====',a,'\n'+t[:lim]); ok=True; break
    if not ok: print('??',a)
