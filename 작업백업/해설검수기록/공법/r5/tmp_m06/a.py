import sys,re
f=sys.argv[1]; s=open('/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'+f+'.txt').read().split('\n')
mx=int(sys.argv[2])
hd=re.compile(r'^\W*(제\d+조(의\d+)?)\b')
for a in sys.argv[3:]:
    a,_,pat=a.partition('/')
    on=False;o=[]
    for l in s:
        if l.startswith('부칙'): break
        m=re.match(r'^[#*\s]*(제\d+조(?:의\d+)?)\s*[\(*]',l)
        if m: 
            on=(m.group(1)==a)
        if on and l.strip(): o.append(l)
    t='\n'.join(x for x in o if not pat or re.search(pat,x))
    print('=='+f+' '+a); print(t[:mx])
