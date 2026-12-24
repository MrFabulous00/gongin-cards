import sys,re
f,*ns=sys.argv[1:]
L=open(f'/tmp/claude-0/s/364942225450/scratchpad/gb/법조문/{f}.txt').read().split('\n')
on=False
for l in L:
    m=re.match(r'#*\s*(제\d+조(?:의\d+)?)\s*[\(（ ]',l)
    if m: on = m[1] in ns
    elif re.match(r'#+ ',l) and not m: on=False
    if on: print(l)
