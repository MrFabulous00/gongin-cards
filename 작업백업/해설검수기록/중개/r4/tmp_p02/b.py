import re,sys
B='/tmp/claude-0/s/364942225450/scratchpad/jc/'
D=[(l.strip(),open(B+'prec/'+l.strip(),errors='replace').read()) for l in open(B+'r4/tmp_p02/pool.txt')]
D=[(a,re.sub(r'\s+',' ',b)) for a,b in D]
W=int(sys.argv[1]) if len(sys.argv)>1 else 250
for l in sys.stdin:
    l=l.strip()
    if not l: continue
    R=re.compile(l); H=[(a,b) for a,b in D if R.search(b)]
    print('\n####',l,len(H))
    for a,b in H[:7]:
        m=R.search(b); print('*',a.split('/')[-1][4:-3],'>',b[max(0,m.start()-W):m.end()+W])
