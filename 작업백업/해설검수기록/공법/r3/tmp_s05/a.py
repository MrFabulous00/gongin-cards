import sys,re
J='/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/'
t=open(J+sys.argv[1]+'.txt',encoding='utf-8').read()
i=t.find('\n부칙'); 
L=t.split('\n')
for a in sys.argv[2:]:
    p=False;out=[]
    for l in L:
        m=re.match(r'^[#\s\[]*(제\d+조(?:의\d+)?)\s*[\(（]',l)
        if m:
            if p: break
            if m.group(1)==a: p=True
        if p: out.append(l.strip()[:700])
    print('\n'.join(out)); print('--')
