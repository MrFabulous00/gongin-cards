import sys,re
f=sys.argv[1]; 
if f.startswith('now'): f='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/도시및주거환경정비법_'+{'nowL':'법률','nowD':'시행령','nowR':'시행규칙'}[f]+'.txt'
t=open(f if '/' in f else f+'.txt').read().split('\n')
for a in sys.argv[2:]:
    on=0
    for x in t:
        if x.startswith('#'): 
            if on: break
            if re.match(r'#+ '+a+r'[ (]',x): on=1
        if on and x.strip(): print(x)
    print('---' if on else f'!! {a} 없음')
