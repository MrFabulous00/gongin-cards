import sys,re,glob
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
f=sys.argv[1]; 
t=open(J+f+'.txt',encoding='utf8').read().split('\n')
for q in sys.argv[2:]:
    m=0
    q,_,lim=q.partition(':'); lim=int(lim or 2500)
    for i,l in enumerate(t):
        if re.match(r'^[\s#*]*제%s조%s[ (（]'%((q.split('의')+[''])[0], ('의'+q.split('의')[1]) if '의' in q else ''),l):
            out=[l]
            for k in t[i+1:]:
                if re.match(r'^[\s#*]*제\d+조(의\d+)?[ (]',k): break
                out.append(k)
            print('>>',f,('\n'.join(out))[:lim]); m=1; break
    if not m: print('없음',q)
