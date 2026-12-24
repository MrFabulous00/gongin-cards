import sys,re,glob
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
w=int(sys.argv[2]) ; t=open(J+sys.argv[1]+'.txt').read().split('\n')
for a in sys.argv[3:]:
    a,_,pat=a.partition('/')
    for i,l in enumerate(t):
        if l.startswith('##### '+a+' '):
            print(l);j=i+1
            while j<len(t) and not t[j].startswith('#'):
                if not pat or re.search(pat,t[j]): print(t[j][:w])
                j+=1
            break
    else: print('없음',a)
