import sys,re
f=sys.argv[1]; 
t=open(f'/tmp/claude-0/s/364942225450/scratchpad/jc/법조문/{f}.txt').read()
L=t.split('\n')
for a in sys.argv[2:]:
    i=[k for k,x in enumerate(L) if re.match(r'^#*\s*'+a+r'\s*[\(（]',x)]
    if not i: print('없음',a); continue
    k=i[0]; out=[L[k]]
    for x in L[k+1:]:
        if re.match(r'^#*\s*제\d+조(의\d+)*\s*[\(（]',x) or re.match(r'^#+\s*제\d+[장절]',x): break
        if x.strip(): out.append(x)
    print('\n'.join(out)); print('---')
