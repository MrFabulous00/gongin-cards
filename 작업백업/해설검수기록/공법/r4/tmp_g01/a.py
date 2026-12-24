import sys,re
R='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
f=sys.argv[1]; M=int(sys.argv[2])
t=open(R+f+'.txt').read()
P=re.split(r'(?m)^(?=#{3,6} 제\d+조)',t)
for a in sys.argv[3:]:
    a,_,k=a.partition('~')
    for p in P:
        if re.match(r'#+ '+a+r'(?!의)[ (]',p):
            if k:
                L=[l for l in p.split('\n') if re.search(k,l)]; print('■',f,a,'\n'+'\n'.join(L)[:M])
            else: print('■',f,p[:M])
