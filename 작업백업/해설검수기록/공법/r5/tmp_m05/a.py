import sys,re,glob
P='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
S={'국법':'국토의계획및이용에관한법률_법률','국영':'국토의계획및이용에관한법률_시행령','개법':'도시개발법_법률','개영':'도시개발법_시행령','개칙':'도시개발법_시행규칙','정법':'도시및주거환경정비법_법률','정영':'도시및주거환경정비법_시행령','정칙':'도시및주거환경정비법_시행규칙','건법':'건축법_법률','건영':'건축법_시행령','건칙':'건축법_시행규칙','주법':'주택법_법률','주영':'주택법_시행령','주칙':'주택법_시행규칙','농법':'농지법_법률','농영':'농지법_시행령'}
for x in sys.argv[1:]:
    k,n=x.split(':'); L=open(P+S.get(k,k)+'.txt').read().split('\n')
    m=re.match(r'(\d+)(?:의(\d+))?$',n)
    pat=re.compile(r'^\W*제%s조%s\s*\('%(m[1],'의'+m[2] if m[2] else ''))
    i=next((i for i,l in enumerate(L) if pat.search(l)),None)
    print('=====',x)
    if i is None: print('none');continue
    j=i+1
    while j<len(L) and not re.match(r'^\W*제\d+조(의\d+)?\s*\(',L[j]) and not L[j].startswith('부칙'): j+=1
    print('\n'.join(l for l in L[i:j] if l.strip()))
