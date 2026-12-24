import sys,re
A={'국':'국토의계획및이용에관한법률','도':'도시개발법','정':'도시및주거환경정비법','건':'건축법','주':'주택법','농':'농지법'}
K={'법':'법률','영':'시행령','칙':'시행규칙'}
B='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
cache={}
for spec in sys.argv[1:]:
    p=spec.split(':'); law,art=p[0],p[1]; lim=int(p[2]) if len(p)>2 and p[2] else 2500
    pat=p[3] if len(p)>3 else None
    f=B+A[law[0]]+'_'+K[law[1]]+'.txt'
    L=cache.setdefault(f,open(f).read().split('\n'))
    m=re.compile(r'^#+ 제%s\s*[\( ]'%re.escape(art.replace('-','조의') if '-' in art else art+'조'))
    s=[i for i,l in enumerate(L) if m.match(l)]
    print('=====',spec, 'n=',len(s))
    if not s: continue
    i=s[0]; j=i+1
    while j<len(L) and not re.match(r'^#+ ',L[j]): j+=1
    t='\n'.join(x for x in L[i:j] if x.strip())
    if pat: t='\n'.join(x for x in t.split('\n') if re.search(pat,x))
    print(t[:lim])
